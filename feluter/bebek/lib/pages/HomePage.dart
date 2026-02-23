import 'package:flutter/material.dart';

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  int currentPageIndex = 0;

  @override
  Widget build(BuildContext context) {
    final List<Widget> pages = [
      homePage(),
      notificationsPage(),
      messagesPage(),
    ];

    return Scaffold(
      bottomNavigationBar: NavigationBar(
        selectedIndex: currentPageIndex,
        onDestinationSelected: (int index) {
          setState(() {
            currentPageIndex = index;
          });
        },
        destinations: const [
          NavigationDestination(
            icon: Icon(Icons.home_outlined),
            selectedIcon: Icon(Icons.home),
            label: 'Home',
          ),
          NavigationDestination(
            icon: Badge(child: Icon(Icons.notifications_sharp)),
            label: 'Notifications',
          ),
          NavigationDestination(
            icon: Badge(label: Text('2'), child: Icon(Icons.messenger_sharp)),
            label: 'Messages',
          ),
        ],
      ),
      body: pages[currentPageIndex],
    );
  }

  // ================= HOME =================
  Widget homePage() {
    return Column(
      children: [
        Padding(
          padding: const EdgeInsets.only(top: 20, bottom: 10),
          child: Row(
            mainAxisAlignment: MainAxisAlignment.spaceEvenly,
            children: const [
              Text('BERITA KEMARIN', style: TextStyle(fontWeight: FontWeight.bold)),
              Text('BERITA TERKINI', style: TextStyle(fontWeight: FontWeight.bold)),
              Text('BERITA BESOK', style: TextStyle(fontWeight: FontWeight.bold)),
            ],
          ),
        ),
        Card(
          child: Column(
            children: [
              Image.asset('assets/rusu.jpg', fit: BoxFit.cover),
              const Padding(
                padding: EdgeInsets.all(10),
                child: Text(
                  'Sampah bisa membuat kamu tersiksa',
                  style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
                ),
              ),
            ],
          ),
        ),
        Expanded(
          child: ListView(
            children: [
              newsListItem(),
              newsListItem(),
            ],
          ),
        ),
      ],
    );
  }

  // ================= NOTIFICATIONS =================
  Widget notificationsPage() {
    return const Padding(
      padding: EdgeInsets.all(8),
      child: Column(
        children: [
          Card(
            child: ListTile(
              leading: Icon(Icons.notifications),
              title: Text('Notification 1'),
              subtitle: Text('This is a notification'),
            ),
          ),
          Card(
            child: ListTile(
              leading: Icon(Icons.notifications),
              title: Text('Notification 2'),
              subtitle: Text('This is a notification'),
            ),
          ),
        ],
      ),
    );
  }

  // ================= MESSAGES =================
  Widget messagesPage() {
    return ListView.builder(
      reverse: true,
      itemCount: 2,
      itemBuilder: (context, index) {
        return Align(
          alignment:
              index == 0 ? Alignment.centerRight : Alignment.centerLeft,
          child: Container(
            margin: const EdgeInsets.all(8),
            padding: const EdgeInsets.all(8),
            decoration: BoxDecoration(
              color: Colors.amber,
              borderRadius: BorderRadius.circular(8),
            ),
            child: Text(index == 0 ? 'Hello' : 'Hi!'),
          ),
        );
      },
    );
  }

  // ================= NEWS ITEM =================
  Widget newsListItem() {
    return Container(
      margin: const EdgeInsets.all(8),
      padding: const EdgeInsets.all(8),
      decoration: BoxDecoration(border: Border.all(color: Colors.grey)),
      child: Row(
        children: [
          Image.asset(
            'assets/rusu.jpg',
            width: 100,
            height: 100,
            fit: BoxFit.cover,
          ),
          const SizedBox(width: 10),
          const Expanded(
            child: Text(
              'Buang sampah pada tempatnya!',
              style: TextStyle(fontSize: 16),
            ),
          ),
        ],
      ),
    );
  }
}
