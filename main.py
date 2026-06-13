import flet as ft
from flet_video import Video, VideoMedia

# -------------------- GLASS CARD --------------------
def glass(content, width=None):
    return ft.Container(
        width=width,
        padding=20,
        border_radius=20,
        bgcolor=ft.Colors.with_opacity(0.06, ft.Colors.WHITE),
       
        content=content,
    )

# -------------------- certs CARD --------------------
def cert(title, image_file, pdf_file):
    async def open_pdf(e):
        print(pdf_file)
        await e.page.launch_url(pdf_file)

    return glass(
        ft.Column(
            [
                ft.GestureDetector(
                    content=ft.Image(
                        src=image_file,
                        width=900,
                        height=300,
                        fit="contain",
                    ),
                    on_tap=open_pdf,
                ),

                ft.Text(title, size=16, weight=ft.FontWeight.BOLD),
                ft.Text("Click image to open certificate PDF",
                        size=11,
                        color=ft.Colors.GREY_400),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=12,
        )
    )

# -------------------- TIMELINE CARD --------------------
def timeline_card(item):

    return ft.Container(
        width=230,   
        height=150,  

        border_radius=20,
        padding=14,  

        bgcolor="#111827",

        border=ft.border.Border(
            left=ft.border.BorderSide(1.5, item["color"]),
            top=ft.border.BorderSide(1.5, item["color"]),
            right=ft.border.BorderSide(1.5, item["color"]),
            bottom=ft.border.BorderSide(1.5, item["color"]),
        ),

        shadow=ft.BoxShadow(
            spread_radius=0,
            blur_radius=18,
            color=ft.Colors.with_opacity(0.2, item["color"]),
            offset=ft.Offset(0, 4),
        ),

        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Icon(
                            item["icon"],
                            color=item["color"],
                            size=24,   
                        ),

                        ft.Container(expand=True),

                        ft.Container(
                            padding=ft.padding.Padding(
                               left=8,
                                right=8,
                               top=3,
                               bottom=3
                            ),
                            bgcolor=item["color"],
                            border_radius=15,
                            content=ft.Text(
                                item["week"],
                                color="white",
                                size=10,
                                weight=ft.FontWeight.BOLD,
                            ),
                        ),
                    ]
                ),

                ft.Text(
                    item["title"],
                    size=16,  
                    weight=ft.FontWeight.BOLD,
                    color="white",
                ),

                ft.Divider(height=5, color=item["color"]),

                ft.Text(
                    item["desc"],
                    color="#D1D5DB",
                    size=12,  
                ),
            ],
            spacing=10,  
        ),
    )

timeline_items = [
        {
            "week": "Week 1",
            "title": "Project Formation",
            "desc": "Joined the project team, assigned roles, and reviewed semester requirements.",
            "color": "#06B6D4",
            "icon": ft.Icons.GROUPS,
        },
        {
           "week": "Week 2",
           "title": "Environment Setup",
           "desc": "Configured Expo, React Native, Firebase, GitHub, and Expo Go.",
           "color": "#06B6D4",
           "icon": ft.Icons.SETTINGS,
        },
        {
           "week": "Week 3",
           "title": "Idea Brainstorming",
           "desc": "Researched engineering problems and developed app concepts.",
           "color": "#10B981",
          "icon": ft.Icons.LIGHTBULB,
        },
        {
           "week": "Week 4",
            "title": "Project Pitch",
           "desc": "Presented ideas, received feedback, and finalized project concept.",
           "color": "#10B981",
           "icon": ft.Icons.CAMPAIGN,
        },
        {
           "week": "Week 5",
           "title": "SRS Planning",
            "desc": "Defined project scope, target users, and system overview.",
           "color": "#F59E0B",
           "icon": ft.Icons.DESCRIPTION,
        },
        {
           "week": "Week 6",
           "title": "Requirements Analysis",
           "desc": "Documented functional requirements and Firebase data model.",
           "color": "#F59E0B",
           "icon": ft.Icons.ANALYTICS,
        },
        {
           "week": "Week 7",
           "title": "System Design",
           "desc": "Created use case diagrams and non-functional requirements.",
           "color": "#F59E0B",
           "icon": ft.Icons.ACCOUNT_TREE,
        },
        {
           "week": "Week 8",
           "title": "SRS Completion",
           "desc": "Reviewed and finalized System Requirements Specification.",
           "color": "#F59E0B",
           "icon": ft.Icons.CHECK_CIRCLE,
        },
        {
           "week": "Week 9",
           "title": "UI Wireframes",
           "desc": "Designed onboarding screens and navigation flow in Figma.",
            "color": "#8B5CF6",
            "icon": ft.Icons.DESIGN_SERVICES,
        },
        {
            "week": "Week 10",
            "title": "Prototype Screens",
            "desc": "Created dashboards, forms, and feature screens.",
            "color": "#8B5CF6",
            "icon": ft.Icons.DASHBOARD,
        },
        {
            "week": "Week 11",
            "title": "Interactive Prototype",
            "desc": "Connected screens and improved user journeys.",
            "color": "#8B5CF6",
            "icon": ft.Icons.ROUTE,
        },
        {
           "week": "Week 12",
           "title": "Prototype Refinement",
           "desc": "Improved UX and prepared prototype presentation.",
           "color": "#8B5CF6",
            "icon": ft.Icons.AUTO_FIX_HIGH,
        },
        {
            "week": "Week 13",
            "title": "App Development",
            "desc": "Implemented features and integrated Firebase services.",
            "color": "#EF4444",
            "icon": ft.Icons.CODE,
        },
        {
            "week": "Week 14",
            "title": "Final Sprint",
            "desc": "Testing, bug fixes, deployment preparation, and final polish.",
            "color": "#EF4444",
            "icon": ft.Icons.ROCKET_LAUNCH,
        },
]

# -------------------- build timeline --------------------
def build_timeline():

    cards = []

    for item in timeline_items:
        cards.append(
            ft.Container(
                content=timeline_card(item),
                col={"xs": 12, "sm": 6, "md": 4, "lg": 3},
            )
        )

    return ft.Container(
        width=1000,  # same width as glass sections
        content=ft.Column(
            [
                ft.Text(
                    "QuoteWise Project Timeline",
                    size=34,
                    weight=ft.FontWeight.BOLD,
                    color="white",
                ),

                ft.Container(height=15),

                ft.ResponsiveRow(
                    cards,
                    alignment=ft.MainAxisAlignment.CENTER,
                    run_spacing=20,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
    )
# -------------------- MAIN APP --------------------
def main(page: ft.Page):
    page.title = " whizzy's Portfolio"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#050b18"
    page.padding = 30
    page.scroll = ft.ScrollMode.AUTO

    # CENTER EVERYTHING
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    # -------------------- REFS--------------------

   # ---------------- HERO ----------------
    hero = glass(
        ft.Column(
            [
                # ---------------- PROFILE PIC ----------------
                ft.Container(
                    content=ft.CircleAvatar(
                        radius=80,
                        foreground_image_src="profile.jpg",
                        bgcolor=ft.Colors.CYAN_700,
                    ),
                    alignment=ft.alignment.Alignment(0, 0),
                ),

                ft.Container(height=15),

                # ---------------- NAME ----------------
                ft.Text(
                    "ERIKSON SHAPWA",
                    size=42,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER,
                ),

                ft.Text(
                    "WHIZZY",
                    size=30,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER,
                ),

                ft.Text(
                    "Engineering student • Problem Solver • Entrepreneur",
                    text_align=ft.TextAlign.CENTER,
                ),

                ft.Text(
                    "Firebase Assitant Developer - QuoteWise Project",
                    color=ft.Colors.CYAN_300,
                    text_align=ft.TextAlign.CENTER,
                ),

                ft.Container(height=20),

                # ---------------- BUTTONS ----------------
                ft.Row(
                    [
                        ft.Button(
                            content=ft.Text("Explore Work"),
                            on_click=lambda e: page.scroll_to(offset=1000),
                        ),

                        ft.Button(
                            content=ft.Text("Contact Me"),
                            on_click=lambda e: page.scroll_to(offset=10000),
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=10,
        ),
        width=1000,
    )
    # ---------------- ABOUT ----------------
    about = glass(
        ft.Column(
            [
                ft.Text("About Me", size=26, weight=ft.FontWeight.BOLD),
                ft.Text(
                    "Engineering student building real-world systems. Interests include software development, "
                    "day trading, and real estate exploration."
                )
            ],
            spacing=10
        ),
        width=1000
    )

   # ---------------- INTERESTS ----------------

    interests = ft.Container(
        width=1000,
        content=ft.Column(
            [
                ft.Text(
                   "Interests",
                   size=28,
                   weight=ft.FontWeight.BOLD,
                   text_align=ft.TextAlign.CENTER,
                ),

                ft.Row(
                    [
                        # Football
                        ft.Container(
                           width=180,
                            content=ft.Column(
                                [
                                    ft.Image(
                                       src="football.jpg",
                                        width=150,
                                        height=120,
                                        fit="cover",
                                    ),
                                    ft.Text(
                                       "Football",
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                        ),

                        # Trading
                        ft.Container(
                            width=180,
                            content=ft.Column(
                                [
                                    ft.Image(
                                        src="trading.jpg",
                                        width=150,
                                        height=120,
                                        fit="cover",
                                    ),
                                    ft.Text(
                                       "Trading",
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                        ),

                        # Reading
                        ft.Container(
                            width=180,
                            content=ft.Column(
                                [
                                    ft.Image(
                                        src="reading.jpg",
                                        width=150,
                                        height=120,
                                        fit="cover",
                                    ),
                                    ft.Text(
                                        "Reading Books",
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                        ),

                        # Research
                        ft.Container(
                            width=180,
                            content=ft.Column(
                                [
                                    ft.Image(
                                       src="researching.jpg",
                                       width=150,
                                       height=120,
                                       fit="cover",
                                    ),
                                    ft.Text(
                                       "Researching",
                                        text_align=ft.TextAlign.CENTER,
                                    ),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                        ),
                    ],
                    wrap=True,
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=40,
                    run_spacing=20,
                ),
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
        ),
    )
    
    # ---------------- TIMELINE ----------------

    timeline = ft.Column(
        controls=[
            build_timeline()
        ]
    )
    
    # ---------------- GITHUB EVIDENCE ----------------

    github_evidence = glass(
        ft.Column(
            [
                ft.Text(
                    "GitHub Evidence",
                    size=26,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER,
                ),

                ft.Text(
                    " Github Commit History ",
                    size=18,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.CYAN_300,
                ),

                # -------- IMAGE 1 --------
                ft.Column(
                    [
                        ft.Text("Commit Evidence 1", weight=ft.FontWeight.BOLD),
                        ft.Image(
                            src="commit1.png",
                            height=500,
                            fit="contain",
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                ),

                ft.Divider(),

                # -------- IMAGE 2 --------
                ft.Column(
                    [
                        ft.Text("Commit Evidence 2", weight=ft.FontWeight.BOLD),
                        ft.Image(
                            src="commit2.png",
                            height=500,
                            fit="contain",
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=10,
                ),

                ft.Divider(),

                # -------- IMAGE 3 --------
                ft.Column(
                    [
                        ft.Text("Commit Evidence 3", weight=ft.FontWeight.BOLD),
                        ft.Image(
                            src="commit3.png",
                            height=300,
                            fit="contain",
                        ),
                    ],
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=5,
                ),
            ],
            spacing=25,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        width=1000,
    )

    # ---------------- TECHNICAL BLOG ----------------

    technical_blog = glass(
        ft.Column(
            [
                ft.Text(
                    "Technical Blog",
                    size=32,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Divider(),

                # BLOG POST 1

                ft.Text(
                    "1. Firebase Authentication in Mobile Applications",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    """As a Firebase Assistant Developer, one of my primary responsibilities was helping implement the authentication system for our engineering mobile application. Authentication is an essential component of modern mobile applications because it ensures that only authorized users can access application features and data.
                 Firebase Authentication provides a secure and scalable solution for user registration, login, and account management. Our application used email and password authentication, allowing users to create accounts and securely access the system. Firebase manages password encryption and user verification, reducing security risks and development complexity.
                 The registration workflow begins when a user enters their details into the registration form. Firebase Authentication validates the email and password before creating a unique account identifier (UID) for that user. Once authentication is successful, the application grants access to protected features.
                 One challenge encountered during implementation was ensuring proper validation and error handling when users entered invalid information. This was solved by displaying user-friendly error messages and validating form fields before sending data to Firebase.
                 Through this process, I gained practical experience in authentication workflows, cloud-based security, and user account management using Firebase services.
                    """,
                    size=16,
                    text_align=ft.TextAlign.JUSTIFY,
            
                ),

                ft.Text(
                   "Recommended Learning Video:",
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    "https://www.youtube.com/watch?v=PKwu15ldZ7k",
                    selectable=True,
                    color=ft.Colors.BLUE,
                ),

                ft.Divider(),

                # BLOG POST 2

                ft.Text(
                    "2. Using Firebase Firestore for User Data Storage",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    """
                    Firebase Authentication stores login credentials, but additional user information must be stored separately. For this purpose, our project used Firebase Firestore, a cloud-hosted NoSQL database designed for real-time applications.

                    After a user successfully registered, the application created a Firestore document containing profile information such as the user's name, email address, role, and account creation date. This information was linked to the user's unique Firebase Authentication identifier.

                    Firestore stores information in collections and documents rather than traditional tables. This structure provides flexibility and allows data to scale efficiently as the application grows.

                    A key benefit of Firestore is real-time synchronization. Changes made to database records can instantly appear on connected devices without requiring page refreshes. This feature makes Firestore ideal for collaborative and data-driven mobile applications.

                    Working with Firestore improved my understanding of cloud databases, document structures, CRUD operations, and secure data management practices.
                    """,
                    size=16,
                    text_align=ft.TextAlign.JUSTIFY,
                ),

                ft.Text(
                    "Recommended Learning Video:",
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    "https://www.youtube.com/watch?v=jCY6DH8F4oc",
                    selectable=True,
                    color=ft.Colors.BLUE,
                ),

                ft.Divider(),

                # BLOG POST 3

                ft.Text(
                    "3. Integrating Firebase Services with React Native",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    """
                    A major advantage of Firebase is its seamless integration with React Native applications. During the project, Firebase Authentication and Firestore worked together to provide a complete user management solution.

                    When a user registered, Firebase Authentication created the account while Firestore stored the user's profile information. During login, Firebase verified the user's credentials and granted access to application features. This combination ensured both security and efficient data management.

                    React Native communicates with Firebase through the Firebase JavaScript SDK. This allows developers to perform authentication, database operations, and data retrieval using simple asynchronous functions.

                    One important lesson learned was the importance of asynchronous programming. Firebase operations take time to complete because they communicate with cloud servers. Using async and await helped ensure that data was processed correctly before moving to the next operation.

                    This experience strengthened my understanding of mobile application architecture, cloud computing concepts, and backend service integration.
                    """,
                    size=16,
                    text_align=ft.TextAlign.JUSTIFY,
                ),

                ft.Text(
                    "Recommended Learning Video:",
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    "https://www.youtube.com/watch?v=2hR-uWjBAgw",
                    selectable=True,
                    color=ft.Colors.BLUE,
                ),

                ft.Divider(),

                # CONTRIBUTION SUMMARY

                ft.Text(
                    "My Contribution Summary",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                ),

                ft.Text(
                    """
                   Role: Firebase Assistant Developer

                    Responsibilities:
                    • Assisted with implementing Firebase Authentication.
                    • Helped develop user registration and login functionality.
                    • Integrated Firebase Firestore for storing user profile information.
                    • Tested authentication workflows and user validation.
                    • Assisted in troubleshooting authentication and database issues.
                    • Verified that user information was correctly stored after registration.

                    Skills Developed:
                    • Firebase Authentication
                    • Firebase Firestore
                    • React Native Integration
                    • Cloud Database Management
                    • User Authentication Security
                    • Asynchronous Programming
                    """,
                    size=16,
                    text_align=ft.TextAlign.JUSTIFY,
                ),

                ft.Divider(),

                # VIDEO SECTION

                 ft.Text(
                    "Contribution Demonstration Video",
                    size=24,
                    weight=ft.FontWeight.BOLD,
                ),


                
                Video(
                    playlist=[
                            VideoMedia(
                                resource="my_contribution.mp4"
                            )
                    ],
                    width=800,
                    aspect_ratio=16 / 9,
                    autoplay=False,
                    volume=100,
                ),
            ],
            spacing=10,
        ),
        width=1000,
    )
    # ---------------- CERTIFICATES ----------------
    certs = glass(
        ft.Column(
            [
                ft.Text(
                    "MATLAB Achievement Hub",
                    size=26,
                    weight=ft.FontWeight.BOLD,
                    text_align=ft.TextAlign.CENTER
                ),
                ft.ResponsiveRow(
                    [
                        ft.Container(cert( "MATLAB Onramp", "cert1.jpg","cert1.pdf"), col={"sm":12,"md":6}),
                        ft.Container(cert( "Simlink Onramp", "cert2.jpg","cert2.pdf"), col={"sm":12,"md":6}),
                        ft.Container(cert("Programming constructs", "cert3.jpg","cert3.pdf"), col={"sm":12,"md":6}),
                        ft.Container(cert( "Exprore Data With MATLAB Plots", "cert4.jpg","cert4.pdf"), col={"sm":12,"md":6}),
                        ft.Container(cert( "Make and Manipulate Matrices", "cert5.jpg","cert5.pdf"), col={"sm":12,"md":6}),
                        ft.Container(cert("Simlink fundamentals", "cert6.jpg","cert6.pdf"), col={"sm":12,"md":6}),
                        ft.Container(cert("Calculations with Matrices and Vectors", "cert7.jpg","cert7.pdf"), col={"sm":12,"md":6}),
                        ft.Container(cert("signal processing Onramp", "cert8.jpg","cert8.pdf"), col={"sm":12,"md":6}),
                    ],
                    spacing=20,
                    run_spacing=20,
                )
            ],
            spacing=20
        ),
       width=1000
    )
    # ---------------- CONTACT ----------------
    contact = ft.Column(
        
        controls=[
            glass(
                ft.Column(
                    [
                        ft.Text("Contact", size=26, weight=ft.FontWeight.BOLD),
                        ft.Text("Email: ericksenwhizzboy04@gmail.com"),
                        ft.Text("GitHub: Erikson-whizzy"),
                        ft.Text("Instagram: ericksen_whizzboy")
                    ],
                    spacing=8
                ),
                width=1000
            )
        ]
    )

    # ---------------- PAGE LAYOUT ----------------
    page.add(
        ft.Column(
            [
                hero,
                about,
                interests,
                timeline,
                github_evidence,
                technical_blog,
                certs,
                contact
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=25
        )
    )

ft.run(main, assets_dir="assets")
