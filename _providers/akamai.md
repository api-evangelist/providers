---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 238
  human_in_the_loop: 1
  name: Akamai Agentic Access
  operation_count: 501
  slug: akamai-agentic-access
  summary_line: 501 operations · 238 acting · 1 human-in-the-loop
api_count: 13
apis:
- description: Adaptive Media Delivery supports Token Authentication. You can apply it to generate unique tokens and include them in requests for your content. Akamai validates these tokens to grant access to your m
  name: Akamai Access Revocation API
  slug: akamai-access-revocation-api
- description: The Adaptive Acceleration service takes advantage of the Server Push feature thats available with the HTTP/2 protocol, and Automatic Preconnect to increase page load speed.
  name: Akamai Adaptive Acceleration API
  slug: akamai-adaptive-acceleration-api
- description: Akamai MFA provides strong secondary authentication to cloud, on-premises, web-based, SaaS, and IaaS applicationsin addition to your primary verification mechanism, like the identity provider (IdP) sy
  name: Akamai MFA API
  slug: akamai-mfa-api
- description: The Alerts API allows you to configure notifications about significant changes to your traffic based on continual tracking by Akamais network monitoring platform. It allows you to create and modify al
  name: Akamai Alerts API
  slug: akamai-alerts-api
- description: Like API Keys and Traffic Management in Akamai Control Center, this API lets you create and manage API keys that serve as unique identifiers for API consumers. API keys exist inside top-level units ca
  name: Akamai API Keys and Traffic Management API
  slug: akamai-api-keys-and-traffic-management-api
- description: This API allows the Licensed CDN (LCDN) Operator to create sites, nodes, and attribute types for LCDN or LMS products on the Aura platform. This API does not support the deployment of individual produ
  name: Akamai Aura Infrastructure API
  slug: akamai-aura-infrastructure-api
- description: This API allows the LCDN Operator or Content Provider to purge content on the Aura LCDN. Purging removes outdated or unwanted content. Content can be purged one asset at a time, as a list of assets, o
  name: Akamai Aura LCDN Content Control API
  slug: akamai-aura-lcdn-content-control-api
- description: This API allows the LCDN Operator or Content Provider to define which content will be ingested, cached, and delivered by an Aura LCDN.This API allows the CDN operator or content provider to manage the
  name: Akamai Aura LCDN Content Delivery API
  slug: akamai-aura-lcdn-content-delivery-api
- description: This API allows the Licensed CDN (LCDN) Operator to deploy and manage service instances for the LCDN product on the Aura platform.
  name: Akamai Aura LCDN Deployment API
  slug: akamai-aura-lcdn-deployment-api
- description: This API allows the Licensed CDN (LCDN) Operator to manage mapping configuration objects for the LCDN product on the Aura platform.
  name: Akamai Aura LCDN Mapping API
  slug: akamai-aura-lcdn-mapping-api
- description: This API allows the Licensed CDN (LCDN) Operator to manage LCDN service configuration on the Aura platform.
  name: Akamai Aura LCDN Services API
  slug: akamai-aura-lcdn-services-api
- description: The Aura Log Streaming API is applicable to all Aura delivery products. This API allows an LCDN or LMS operator to manage the streaming, or export, of transaction logs to external Kafka destinations i
  name: Akamai Aura Log Streaming API
  slug: akamai-aura-log-streaming-api
- description: This API allows the Aura Licensed CDN (LCDN) operator to programmatically block IP addresses associated with a specified IP CIDR block from accessing nodes on the LCDN for a pre-defined period of time
  name: Akamai Aura Network Policy API
  slug: akamai-aura-network-policy-api
- description: This API allows an LCDN operator to configure the AMC to communicate with an external secret store for storing TLS secrets. The API supports only secret stores based on Hashicorp-Vault. Hashicorp-Vaul
  name: Akamai Aura Secret Management API
  slug: akamai-aura-secret-management-api
- description: Manage support requests to resolve any issues with your Akamai applications and services using the Case Management API.
  name: Akamai Case Management API
  slug: akamai-case-management-api
- description: The Client Access Control (CAC) API helps you manage access between your web assets and the edge servers on the Akamai network. With this API you can retrieve information about the CIDR blocks that cu
  name: Akamai Client Access Control API
  slug: akamai-client-access-control-api
- description: The Cloud Access Manager (CAM) API connects the Akamai Intelligent Platform and your cloud provider. Use CAM to enable cloud origin authentication and securely store and manage your cloud provider ori
  name: Akamai Cloud Access Manager API
  slug: akamai-cloud-access-manager-api
- description: Use Cloud Wrapper to reduce origin requests by optimizing connectivity between cloud infrastructures and the Akamai Intelligent Edge.
  name: Akamai Cloud Wrapper Configuration API
  slug: akamai-cloud-wrapper-configuration-api
- description: Cloudlets are value-added applications that complement Akamais core delivery solutions to solve specific business challenges. Cloudlets bring a sites business logic closer to the end user by placing i
  name: Akamai Cloudlets API V3
  slug: akamai-cloudlets-api-v3
- description: You can use the CloudTest API service to plan for peak traffic performance by performance testing your environment safely and at scale to identify areas in your site or app that need strengthening. To
  name: Akamai CloudTest API
  slug: akamai-cloudtest-api
- description: The Contract API provides information about Akamai contracts and the products included in those contracts. With this API, you can retrieve product information for a specified time frame by contract ID
  name: Akamai Contract API
  slug: akamai-contract-api
- description: Now you can use the new version of the DataStream 2 API to capture log data and deliver them to a destination of your choice at low latency. We have redesigned the DataStream API for improved experien
  name: Akamai DataStream 2 API V2
  slug: akamai-datastream-2-api-v2
- description: Edge Diagnostics allows you to diagnose your server, DNS, and network problems from Akamai servers around the world.Once you extend your web content onto the Akamai edge network and apply various Akam
  name: Akamai Edge Diagnostics API
  slug: akamai-edge-diagnostics-api
- description: Welcome to Akamai Edge DNS service. Edge DNS integrates easily with your existing DNS infrastructure to provide a secure, high performance, highly available and scalable solution for DNS hosting. As p
  name: Akamai Edge DNS API V2
  slug: akamai-edge-dns-api-v2
- description: The Enhanced Content Control Utility (ECCU) is one of several supported Akamai purge interfaces. Use ECCU to specify the set of files to refresh on the edge network. Specify directories, file extensio
  name: Akamai Enhanced Content Control Utility (ECCU) API
  slug: akamai-enhanced-content-control-utility-eccu-api
- description: Enterprise Application Access allows you to integrate data path protection, single sign-on, identity access, application security, and management visibility and control for enterprise applications. EA
  name: Akamai Enterprise Application Access API
  slug: akamai-enterprise-application-access-api
- description: The Event Center API lets you access and manage event data available in Akamai Control Center for the contract type and account.This API offers a programmatic alternative to many of the features avail
  name: Akamai Event Center API
  slug: akamai-event-center-api
- description: Event Viewer records events completed through Control Center that are available to site administrators, such as configuration changes, login attempts, and log deliveries.With the Event Viewer API, you
  name: Akamai Event Viewer API
  slug: akamai-event-viewer-api
- description: Akamai periodically refreshes edge server IP addresses for routine maintenance. With Firewall Rules Notification, you can manage who receives email notifications about the planned changes. Akamai prov
  name: Akamai Firewall Rules Notification API
  slug: akamai-firewall-rules-notification-api
- description: The Internet domain name system (DNS) is a distributed system. It allows computer programs to issue queries about domain names which the DNS returns one or more answers to. The most common use for DNS
  name: Akamai Global Traffic Management API
  slug: akamai-global-traffic-management-api
- description: The Global Traffic Management Load Feedback API allows users to submit load data for a GTM domain in either JSON or XML format via POST, and to fetch the current load state via GET.
  name: Akamai Global Traffic Management Load Feedback API
  slug: akamai-global-traffic-management-load-feedback-api
- description: The Traffic Management Reporting API provides read-only reports on GTMs real time statistics. Each call allows you to view traffic, liveness, direct demand, load feedback, and latency on datacenters a
  name: Akamai Global Traffic Management Reporting API
  slug: akamai-global-traffic-management-reporting-api
- description: 'null'
  name: Akamai Identity and Access Management API V3
  slug: akamai-identity-and-access-management-api-v3
- description: The Authentication API provides methods for creating accounts on, and logging in to, websites and apps. Users can create these accounts, and log in, by using one of two approaches:.
  name: Akamai Identity Cloud Authentication API
  slug: akamai-identity-cloud-authentication-api
- description: The Configuration API is a large collection of endpoints revolving around three areas of Identity Cloud administration:.
  name: Akamai Identity Cloud Configuration API
  slug: akamai-identity-cloud-configuration-api
- description: Social login and registration enables users to register and login to your website by using an account created on a social login identity provider (IdP) such as Facebook or Twitter. For example, instea
  name: Akamai Identity Cloud Custom Provider API
  slug: akamai-identity-cloud-custom-provider-api
- description: 'Identity Cloud uses its own terminology when referring to user accounts and to the databases where user account information is stored. In Identity Cloud, the term entity is used when referencing user '
  name: Akamai Identity Cloud Entity and EntityType API
  slug: akamai-identity-cloud-entity-and-entitytype-api
- description: The Hosted Login, OAuth 2.0, and OpenID Connect APIs represent your primary toolset for managing Hosted Login. Most Hosted Login management tasks can only be carried out by using API calls. Keep in mi
  name: Akamai Identity Cloud Hosted Login API
  slug: akamai-identity-cloud-hosted-login-api
- description: Security Event and Information Management (SIEM) is a recognized standard for collecting, aggregating, and analyzing events that take place on a website or within an app. Identity Clouds SIEM event de
  name: Akamai Identity Cloud SIEM Event Service API
  slug: akamai-identity-cloud-siem-event-service-api
- description: The Social API manages and configures social login, the technology enabling users to create, and then log in to, an Identity Cloud website by using their Facebook account, their Twitter account, or an
  name: Akamai Identity Cloud Social API
  slug: akamai-identity-cloud-social-api
- description: Webhooks v3 sends you near real-time notifications any time a user account is created, deleted, or modified. Sometimes these notifications are invaluable in safeguarding your website. For example, a s
  name: Akamai Identity Cloud Webhooks V3 API
  slug: akamai-identity-cloud-webhooks-v3-api
- description: Image and Video Manager transforms a websites images by creating derivative images of various sizes and formats, and dynamically selecting the best image when requested by an end user.The API offers a
  name: Akamai Image and Video Manager API
  slug: akamai-image-and-video-manager-api
- description: The Invoicing API provides data about your Akamai invoices and credit memos.This API offers a programmatic alternative to the Your bills, Bills history, and Notifications features available in the Bil
  name: Akamai Invoicing API V4
  slug: akamai-invoicing-api-v4
- description: Ion is a suite of intelligent performance optimizations and controls that help to deliver superior website and iOS or Android app experiences. It combines the scalability of Akamais global content del
  name: Akamai Ion
  slug: akamai-ion
- description: Part of the Internet of Things (IoT) product, the OTA Updates module enables automotive companies to leverage the Akamai Intelligent Platform to provide a highly scalable, secure, and reliable mechani
  name: Akamai IoT OTA Updates API
  slug: akamai-iot-ota-updates-api
- description: The Token Access Control API allows you to programmatically create, manage, and store collections of public keys. It lets you upload public keys into key collections, activate key collections in the s
  name: Akamai IoT Token Access Control API
  slug: akamai-iot-token-access-control-api
- description: The Linode API lets you programmatically manage the full range of Akamai cloud computing products and services. Here are a few of the things you can do with this API:.
  name: Akamai Linode API
  slug: akamai-linode-api
- description: Media Services Live 4 lets you archive live streams in HLS and DASH formats for use as video on demand (VOD) content. You can use the Live Archive Management (LAM) API to do multiple things:.
  name: Akamai Live Archive Management API
  slug: akamai-live-archive-management-api
- description: Media Delivery Reports let you monitor and identify key trends of your Akamai delivery solutions, including Adaptive Media Delivery, Download Delivery, Object Delivery, and Akamai Cloud Embed (formerl
  name: Akamai Media Delivery Reports API
  slug: akamai-media-delivery-reports-api
- description: This API lets you monitor traffic for your Media Services Live 4 streams. These first-mile reports provide information on ingest quality, availability, and accelerated streams.
  name: Akamai Media Services Live Reports API
  slug: akamai-media-services-live-reports-api
- description: 'The Media Services Live (MSL) Stream Provisioning API lets you publish live streaming media content and retrieve it through the Akamai Intelligent Edge Platform or any content delivery network (CDN). '
  name: Akamai Media Services Live Stream Provisioning API
  slug: akamai-media-services-live-stream-provisioning-api
- description: You can use the mPulse API service to view real-time analytics and user measurement beacons for web sites to observe how real users interact within your sites.
  name: Akamai mPulse API
  slug: akamai-mpulse-api
- description: You can use Mutual TLS Edge Truststore API to create, manage, and activate certificate (CA) sets needed to set up mutual authentication (mTLS) sessions between a client and Akamai edge servers.Each CA
  name: Akamai Mutual TLS Edge Truststore API
  slug: akamai-mutual-tls-edge-truststore-api
- description: You can use the Mutual TLS Origin Keystore API to create, manage, and activate client certificates needed to set up mutual authentication (mTLS) sessions between the origin and Akamai edge servers.
  name: Akamai Mutual TLS Origin Keystore API
  slug: akamai-mutual-tls-origin-keystore-api
- description: NetStorage is a managed service that provides persistent, replicated storage of website content, including images, streaming media files, software, documents, and other digital objects. Content replic
  name: Akamai NetStorage Configuration API
  slug: akamai-netstorage-configuration-api
- description: This API provides various HTTP methods you can use to manage your NetStorage content. Communication uses the Edge network using a HTTP(S) client of your own design. The client could be a web-based bro
  name: Akamai NetStorage Usage API
  slug: akamai-netstorage-usage-api
- description: The Prolexic Analytics API exposes analytics data from Prolexic DDoS protection and monitoring services, such as IP Protect, which provides alerts and network bandwidth time-series data.
  name: Akamai Prolexic Analytics API
  slug: akamai-prolexic-analytics-api
- description: 'Prolexic IP Protect helps shield your site from DDoS attacks: attempts to disrupt your website by overwhelming it with Internet traffic. With IP Protect that isnt a problem, because most Internet traf'
  name: Akamai Prolexic IP Protect Configuration API
  slug: akamai-prolexic-ip-protect-configuration-api
- description: If youre using Akamai Intelligent Platform to deliver your content, you want to see how its performing. The Reporting API provides a wide range of reports, with new reports added periodically, and all
  name: Akamai Reporting API
  slug: akamai-reporting-api
- description: Use the Script Management API to create and view policies. These policies can help minimize performance impacts from third-party JavaScripts used by your site or app.
  name: Akamai Script Management API
  slug: akamai-script-management-api
- description: The Secure Internet Access Enterprise (SIA) Configuration API offers a programmatic interface to manage policy settings to protect against enterprise security and acceptable user policy related events
  name: Akamai Secure Internet Access Enterprise Configuration API V3
  slug: akamai-secure-internet-access-enterprise-configuration-api-v3
- description: The Secure Internet Access Enterprise (SIA) Reporting API lets you access and analyze reports for acceptable user policy (AUP) events, DNS activity, network traffic connections, security connector eve
  name: Akamai Secure Internet Access Enterprise Reporting API V3
  slug: akamai-secure-internet-access-enterprise-reporting-api-v3
- description: The service-level agreement (SLA) API provides programmatic access to SLA test configurations and the resulting reports.SLA tests measure certain availability and performance metrics. The results of t
  name: Akamai Service-Level Agreement API
  slug: akamai-service-level-agreement-api
- description: If youre an administrator who handles Akamai portal accounts and users, use this API to manage your IdP (identity provider) certificates. For details on how to manage all functions and information rel
  name: Akamai Single Sign-On Configuration API
  slug: akamai-single-sign-on-configuration-api
- description: Test Center allows you to test how configuration changes affect your web content on Akamai edge network. Prior to activation, you can check to make sure theyre not behaving in an unexpected manner. Th
  name: Akamai Test Center API
  slug: akamai-test-center-api
- baseURL_template: https://{hostname}/edgekv/v1
  baseurl_source: spec_template
  description: The Access tokens API from Akamai — 2 operation(s) for access tokens.
  name: Akamai Access tokens API
  phrasing_intents:
  - id: post-tokens
    intent: Create an EdgeKV access token
    question: How do I let an EdgeWorker bundle read and write EdgeKV?
  - id: get-tokens
    intent: List EdgeKV access tokens
    question: Which EdgeKV access tokens have I created?
  - id: get-token
    intent: Download an EdgeKV access token
    question: How do I retrieve an EdgeKV access token by name?
  - id: delete-token
    intent: Revoke an EdgeKV access token
    question: How do I revoke an EdgeKV access token so EdgeWorkers stop accessing EdgeKV?
  phrasing_ops: 4
  slug: akamai-access-tokens-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Get the activation history for a configuration.
  name: Akamai Activation history API
  phrasing_intents:
  - id: get-activation-history
    intent: List activation history for a configuration
    question: When was a configuration last activated?
  phrasing_ops: 1
  slug: akamai-activation-history-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Get status information about your activations and activation requests.
  name: Akamai Activation status API
  phrasing_intents:
  - id: get-activations-status
    intent: Check a long-running activation request
    question: Has my long-running activation request finished?
  - id: get-activation
    intent: Check an activation's status
    question: Is my activation finished?
  phrasing_ops: 2
  slug: akamai-activation-status-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Active property hostnames API from Akamai — 2 operation(s) for active property hostnames.
  name: Akamai Active property hostnames API
  phrasing_intents:
  - id: get-property-hostnames
    intent: List active hostnames for a property
    question: Which hostnames are active on my property in staging and production?
  - id: get-property-hostnames-diff
    intent: List hostnames differing between staging and production
    question: Which hostnames on my property differ between staging and production?
  phrasing_ops: 2
  slug: akamai-active-property-hostnames-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Get the list of API endpoints associated with a security policy.
  name: Akamai API endpoints API
  phrasing_intents:
  - id: get-api-endpoints
    intent: List API endpoints in a security policy
    question: Which API endpoints are protected by a Kona Site Defender policy?
  phrasing_ops: 1
  slug: akamai-api-endpoints-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The API privacy API from Akamai — 1 operation(s) for api privacy.
  name: Akamai API privacy API
  phrasing_intents:
  - id: get-api-privacy-settings
    intent: Get an endpoint version's API privacy settings
    question: Is a particular endpoint version public or private?
  - id: put-api-privacy-settings
    intent: Set an endpoint version's API privacy settings
    question: How do I make an endpoint version public?
  phrasing_ops: 2
  slug: akamai-api-privacy-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage API request limits and the actions to take when those limits are met.
  name: Akamai API request constraints API
  phrasing_intents:
  - id: get-api-request-constraints
    intent: List API request constraints and actions
    question: Which APIs have request constraints set in my security policy?
  - id: put-api-request-constraints
    intent: Set the default action for all API request constraints
    question: How do I make every API request constraint alert instead of deny?
  - id: put-api-request-constraints-api
    intent: Change what happens when an API request constraint triggers
    question: How do I block requests that match a specific API request constraint?
  phrasing_ops: 3
  slug: akamai-api-request-constraints-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the attack payload log settings for your security configurations.
  name: Akamai Attack payload logs API
  phrasing_intents:
  - id: get-advanced-settings-attack-payload-logging
    intent: Get attack payload logging settings for a config
    question: Is attack payload logging on for my configuration?
  - id: put-advanced-settings-attack-payload-logging
    intent: Set attack payload logging for a config
    question: How do I turn off attack payload logging for a whole configuration?
  - id: get-policies-attack-payload-logging
    intent: Get attack payload logging for a policy
    question: What attack payload logging settings does one of my policies have?
  - id: put-policies-attack-payload-logging
    intent: Log attack payloads in requests and responses
    question: How do I log the full payloads of requests and responses that contain attacks?
  phrasing_ops: 4
  slug: akamai-attack-payload-logs-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: List all hostnames for a given contract and group.
  name: Akamai Available hostnames API
  phrasing_intents:
  - id: get-selectable-hostnames-per-config
    intent: List hostnames available for a new config
    question: Which hostnames can I add to a new configuration?
  phrasing_ops: 1
  slug: akamai-available-hostnames-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: The Behavioral DDoS profile actions API from Akamai — 2 operation(s) for behavioral ddos profile actions.
  name: Akamai Behavioral DDoS profile actions API
  phrasing_intents:
  - id: get-behavioral-ddos-actions
    intent: List Behavioral DDoS profile actions
    question: Which actions does each Behavioral DDoS profile take when conditions are met?
  - id: put-behavioral-ddos-profile-action
    intent: Change a Behavioral DDoS profile's actions
    question: How do I make a Behavioral DDoS profile deny requests instead of just alerting?
  phrasing_ops: 2
  slug: akamai-behavioral-ddos-profile-actions-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: The Behavioral DDoS profiles API from Akamai — 2 operation(s) for behavioral ddos profiles.
  name: Akamai Behavioral DDoS profiles API
  phrasing_intents:
  - id: post-behavioral-ddos-profile
    intent: Create a Behavioral DDoS profile
    question: How do I add Behavioral DDoS protection for a hostname?
  - id: get-behavioral-ddos-profiles
    intent: List Behavioral DDoS profiles on a config version
    question: What Behavioral DDoS profiles are configured on my security config version?
  - id: delete-behavioral-ddos-profile
    intent: Delete a Behavioral DDoS profile
    question: How do I remove a Behavioral DDoS profile from a config version?
  phrasing_ops: 3
  slug: akamai-behavioral-ddos-profiles-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: The Behavioral DDoS protection profiles API from Akamai — 1 operation(s) for behavioral ddos protection profiles.
  name: Akamai Behavioral DDoS protection profiles API
  phrasing_intents:
  - id: get-behavioral-ddos-profile
    intent: Get a Behavioral DDoS profile
    question: What Behavioral DDoS settings does a WAF config have?
  - id: put-behavioral-ddos-profile
    intent: Modify a Behavioral DDoS profile
    question: How do I change the sensitivity of an existing Behavioral DDoS profile?
  phrasing_ops: 2
  slug: akamai-behavioral-ddos-protection-profiles-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Build API from Akamai — 1 operation(s) for build.
  name: Akamai Build API
  phrasing_intents:
  - id: get-build
    intent: Get the current API build
    question: Which API version and build date is the current release?
  phrasing_ops: 1
  slug: akamai-build-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Bulk activations API from Akamai — 2 operation(s) for bulk activations.
  name: Akamai Bulk activations API
  phrasing_intents:
  - id: post-bulk-activations
    intent: Activate several property versions in one request
    question: How do I activate a batch of property versions at once?
  - id: get-bulk-activation
    intent: Check the status of a bulk activation
    question: Did all the properties in my bulk activation finish?
  phrasing_ops: 2
  slug: akamai-bulk-activations-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Bulk patch API from Akamai — 2 operation(s) for bulk patch.
  name: Akamai Bulk patch API
  phrasing_intents:
  - id: post-bulk-patch
    intent: Apply JSON patches to many property versions
    question: How do I update a set of property versions with JSON patches in one request?
  - id: get-bulk-patch
    intent: Check a bulk patch job's progress
    question: Has my bulk patch of property versions finished?
  phrasing_ops: 2
  slug: akamai-bulk-patch-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Bulk search API from Akamai — 3 operation(s) for bulk search.
  name: Akamai Bulk search API
  phrasing_intents:
  - id: post-bulk-search
    intent: Search many properties or includes asynchronously
    question: How do I search every active property or include version for a JSONPath match in one go?
  - id: post-bulk-search-synch
    intent: Search many properties or includes synchronously
    question: Is there a synchronous bulk search that returns results right away?
  - id: get-bulk-search
    intent: Check a bulk search's results
    question: Has my bulk search finished, and which properties matched?
  phrasing_ops: 3
  slug: akamai-bulk-search-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Bulk versioning API from Akamai — 2 operation(s) for bulk versioning.
  name: Akamai Bulk versioning API
  phrasing_intents:
  - id: post-bulk-version
    intent: Create new versions of several properties
    question: How do I increment the version numbers of a set of properties in one request?
  - id: get-bulk-version
    intent: Check a bulk property versioning job
    question: Has my bulk property versioning job finished?
  phrasing_ops: 2
  slug: akamai-bulk-versioning-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the bypass network lists used with your security policies.
  name: Akamai Bypass network lists API
  phrasing_intents:
  - id: get-bypass-network-lists
    intent: List network lists in bypass settings
    question: Which network lists are included in the bypass network lists for a config version?
  - id: put-bypass-network-lists
    intent: Set network lists in bypass settings
    question: How do I change which network lists bypass security checks in a config version?
  - id: get-bypass-network-lists-per-policy
    intent: List network lists in a policy's bypass settings
    question: Which network lists are bypassed by a specific security policy?
  - id: put-bypass-network-lists-per-policy
    intent: Set network lists in a policy's bypass settings
    question: How do I change which network lists bypass a security policy?
  phrasing_ops: 4
  slug: akamai-bypass-network-lists-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The Cache API from Akamai — 1 operation(s) for cache.
  name: Akamai Cache API
  phrasing_intents:
  - id: get-cache-settings
    intent: Get caching settings for an endpoint version
    question: What cache settings are configured for an endpoint version?
  - id: put-cache-settings
    intent: Edit caching settings for an endpoint version
    question: How do I change the cache max age on an endpoint version?
  phrasing_ops: 2
  slug: akamai-cache-api
- baseURL_template: https://{hostname}/ccu/v3
  baseurl_source: spec_template
  description: Purge by cache tag.
  name: Akamai Cache tag API
  phrasing_intents:
  - id: post-delete-tag
    intent: Delete content by cache tag
    question: How do I permanently delete cached content by tag?
  - id: post-invalidate-tag
    intent: Invalidate content by cache tag
    question: How do I invalidate cached content by tag?
  phrasing_ops: 2
  slug: akamai-cache-tag-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The Categories API from Akamai — 2 operation(s) for categories.
  name: Akamai Categories API
  phrasing_intents:
  - id: post-category
    intent: Create an endpoint category
    question: How do I create a category to tag my endpoints?
  - id: get-categories
    intent: List endpoint categories
    question: Which categories can I use to tag my endpoints?
  - id: get-category
    intent: Get an endpoint category
    question: What are the details of one endpoint category?
  - id: put-category
    intent: Edit an endpoint category
    question: How do I rename or redescribe an existing category?
  - id: delete-category
    intent: Delete an unassigned endpoint category
    question: How do I remove a category I no longer use?
  phrasing_ops: 5
  slug: akamai-categories-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: The Challenge actions API from Akamai — 3 operation(s) for challenge actions.
  name: Akamai Challenge actions API
  phrasing_intents:
  - id: post-challenge-action
    intent: Create a challenge action
    question: How do I add a CAPTCHA challenge to my Akamai configuration?
  - id: get-challenge-actions
    intent: List challenge actions
    question: Which CAPTCHA or challenge actions are configured in my Akamai configuration?
  - id: get-challenge-action
    intent: Get a challenge action
    question: What type and interval does one challenge action use?
  - id: put-challenge-action
    intent: Update a challenge action
    question: How do I change the challenge type or interval of an existing challenge action?
  - id: delete-challenge-action
    intent: Delete a challenge action
    question: How do I stop a JavaScript challenge from firing for a bot?
  - id: put-google-recaptcha-secret-key
    intent: Replace a challenge action's reCAPTCHA secret key
    question: How do I rotate the reCAPTCHA secret key on a challenge action?
  phrasing_ops: 6
  slug: akamai-challenge-actions-api
- baseURL_template: https://{hostname}/cps/v2
  baseurl_source: spec_template
  description: The Changes API from Akamai — 5 operation(s) for changes.
  name: Akamai Changes API
  phrasing_intents:
  - id: get-enrollment-change
    intent: Check a pending certificate change
    question: Has my pending certificate change been processed yet?
  - id: delete-enrollment-change
    intent: Cancel a pending certificate change
    question: Can I cancel a pending certificate change before it deploys?
  - id: get-change-deployment-schedule
    intent: See when a pending change deploys
    question: When is my pending certificate change scheduled to deploy?
  - id: get-change-allowed-input-param
    intent: Get a pending certificate change
    question: What third-party CSR does a pending certificate change expect?
  - id: post-change-allowed-input-param
    intent: Submit input to a pending certificate change
    question: Can I submit a third-party certificate and trust chain to a pending change?
  - id: get-history-changes
    intent: List certificate change history
    question: What certificate changes have been made on my enrollment?
  phrasing_ops: 6
  slug: akamai-changes-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your client reputation profiles.
  name: Akamai Client reputation API
  phrasing_intents:
  - id: get-reputation-profiles-actions
    intent: List reputation profile actions
    question: Which actions are configured on the reputation profiles in my security policy?
  - id: get-reputation-profile-action
    intent: Get a reputation profile's action
    question: What action does one reputation profile take when triggered?
  - id: put-reputation-profile-action
    intent: Change a reputation profile's action
    question: How do I block requests when a reputation profile triggers?
  phrasing_ops: 3
  slug: akamai-client-reputation-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Client settings API from Akamai — 1 operation(s) for client settings.
  name: Akamai Client settings API
  phrasing_intents:
  - id: get-client-settings
    intent: Get the API client's default settings
    question: What default values are set for my API client?
  - id: put-client-settings
    intent: Update the API client's default settings
    question: How do I change the default rule format for my API clients?
  phrasing_ops: 2
  slug: akamai-client-settings-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: The Client-Side Protections & Compliance API from Akamai — 1 operation(s) for client-side protections & compliance.
  name: Akamai Client-Side Protections & Compliance API
  phrasing_intents:
  - id: get-policy-cpc
    intent: Get client-side protection settings
    question: What client-side protection and compliance settings are applied to my policy?
  - id: put-policy-cpc
    intent: Update client-side protection settings
    question: How do I change the client-side protection and compliance settings for a policy?
  phrasing_ops: 2
  slug: akamai-client-side-protections-compliance-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage hostnames you're currently evaluating for a configuration version. If using Web Application Protector, manage hostnames currently in evaluation mode. This mode lets you to see how your configur
  name: 'Akamai Configuration: Evaluation hostnames API'
  phrasing_intents:
  - id: put-protect-eval-hostnames
    intent: Move evaluation hostnames to active protection
    question: How do I move hostnames I've been evaluating into active protection?
  - id: get-selected-hostnames-eval-hostnames
    intent: List evaluation hostnames for a config version
    question: Which hostnames are currently in evaluation mode for a configuration version?
  - id: put-selected-eval-hostnames
    intent: Update the evaluation hostname list
    question: How do I add or remove hostnames from the evaluation list?
  phrasing_ops: 3
  slug: akamai-configuration-evaluation-hostnames-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: The Configuration version diff API from Akamai — 1 operation(s) for configuration version diff.
  name: Akamai Configuration version diff API
  phrasing_intents:
  - id: post-config-versions-diff
    intent: Compare two configuration versions
    question: How do I see what changed between two versions of a configuration?
  phrasing_ops: 1
  slug: akamai-configuration-version-diff-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Get comprehensive details about a security configuration version.
  name: Akamai Configuration version export API
  phrasing_intents:
  - id: post-export-config-version-async-task
    intent: Start an async export of a config version
    question: How do I export a Kona Site Defender config version without waiting?
  - id: get-export-config-version-async-result
    intent: Get an async config version export
    question: Where do I download the exported data from an async config export?
  - id: get-export-config-version-async-task-status
    intent: Check an async config version export
    question: Has my async config version export finished?
  - id: get-export-config-version
    intent: Export a config version with full details
    question: Can I export a configuration version with Bot Manager protections and rate policies included?
  phrasing_ops: 4
  slug: akamai-configuration-version-export-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: The Cookie Settings API from Akamai — 1 operation(s) for cookie settings.
  name: Akamai Cookie Settings API
  phrasing_intents:
  - id: get-advanced-settings-cookie-settings
    intent: Get cookie settings for a config version
    question: What cookie settings are configured for a version of my security config?
  - id: put-advanced-settings-cookie-settings
    intent: Change cookie settings for a config version
    question: How do I make security cookies only go over HTTPS for a config version?
  phrasing_ops: 2
  slug: akamai-cookie-settings-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The CORS API from Akamai — 1 operation(s) for cors.
  name: Akamai CORS API
  phrasing_intents:
  - id: get-cors-settings
    intent: Get an endpoint's CORS settings
    question: Which origins and methods are allowed by CORS on my endpoint version?
  - id: put-cors-settings
    intent: Edit an endpoint's CORS settings
    question: How do I allow credentials on my endpoint's CORS?
  phrasing_ops: 2
  slug: akamai-cors-api
- baseURL_template: https://{hostname}/ccu/v3
  baseurl_source: spec_template
  description: Purge by content provider (CP) code.
  name: Akamai CP code API
  phrasing_intents:
  - id: post-delete-cpcode
    intent: Delete content by CP code
    question: How do I delete cached content for a CP code instead of just invalidating it?
  - id: post-invalidate-cpcode
    intent: Invalidate content by CP code
    question: How do I invalidate cached content for a CP code?
  phrasing_ops: 2
  slug: akamai-cp-code-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Custom behaviors API from Akamai — 2 operation(s) for custom behaviors.
  name: Akamai Custom behaviors API
  phrasing_intents:
  - id: get-custom-behaviors
    intent: List custom XML metadata behaviors
    question: What custom XML metadata behaviors has Akamai configured for me?
  - id: get-custom-behavior
    intent: Get a custom XML metadata behavior
    question: How do I read the XML source of one custom behavior?
  phrasing_ops: 2
  slug: akamai-custom-behaviors-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Custom overrides API from Akamai — 2 operation(s) for custom overrides.
  name: Akamai Custom overrides API
  phrasing_intents:
  - id: get-custom-overrides
    intent: List custom XML overrides
    question: Which custom XML overrides has Akamai set up for me?
  - id: get-custom-override
    intent: Get one custom override
    question: What XML does a specific custom override contain?
  phrasing_ops: 2
  slug: akamai-custom-overrides-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the actions contained in your custom rules. Use custom rules to handle scenarios not covered by the included standard rules or to quickly patch new website vulnerabilities.
  name: Akamai Custom rule actions API
  phrasing_intents:
  - id: get-custom-rules
    intent: List custom rules in a security policy
    question: Which custom rules are configured in my security policy?
  - id: put-custom-rule
    intent: Change a custom rule's action
    question: How do I change what a custom rule does when it matches?
  phrasing_ops: 2
  slug: akamai-custom-rule-actions-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: See which CVEs are covered by App & API Protector. The catalog contains only CVEs that the Akamai Threat Research team is aware of. App & API Protector can identify and block attacks related to the ac
  name: Akamai CVE Protections lookup API
  phrasing_intents:
  - id: get-cves
    intent: List CVEs in the threat catalog
    question: Which CVEs are in Akamai's threat catalog?
  - id: post-subscribe
    intent: Subscribe to CVE notifications
    question: How do I get notified when a specific CVE is exploited?
  - id: get-subscribed
    intent: List my subscribed CVEs
    question: Which CVEs am I subscribed to?
  - id: post-unsubscribe
    intent: Unsubscribe from CVE notifications
    question: How do I stop getting CVE notifications?
  - id: get-cve
    intent: Get details for one CVE
    question: What does a specific CVE cover?
  - id: get-security-coverage
    intent: Check how a CVE is covered
    question: Which attack groups and rules cover a CVE?
  phrasing_ops: 6
  slug: akamai-cve-protections-lookup-api
- baseURL_template: https://{hostname}/edgeworkers/v1
  baseurl_source: spec_template
  description: The Deactivations API from Akamai — 2 operation(s) for deactivations.
  name: Akamai Deactivations API
  phrasing_intents:
  - id: post-deactivations
    intent: Deactivate an EdgeWorker version
    question: How do I take an EdgeWorker version off the staging or production network?
  - id: get-deactivations
    intent: List deactivations of an EdgeWorker
    question: Which versions of my EdgeWorker have been deactivated?
  - id: get-deactivation
    intent: Get an EdgeWorker deactivation
    question: What details are recorded for a specific EdgeWorker deactivation?
  phrasing_ops: 3
  slug: akamai-deactivations-api
- baseURL_template: https://{hostname}/cps/v2
  baseurl_source: spec_template
  description: The Deployments API from Akamai — 4 operation(s) for deployments.
  name: Akamai Deployments API
  phrasing_intents:
  - id: put-change-deployment-schedule
    intent: Change when a change deploys
    question: How do I delay a change until a certain time?
  - id: get-deployments
    intent: List all deployments for an enrollment
    question: Which changes have been deployed to my enrollment?
  - id: get-deployments-production
    intent: Get the production deployment
    question: Which changes are live on production?
  - id: get-deployment-staging
    intent: Get the staging deployment
    question: What changes are deployed to staging?
  phrasing_ops: 4
  slug: akamai-deployments-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Get information about APIs discovered in your traffic that are new or not yet protected under API protections.
  name: Akamai Discovered APIs API
  phrasing_intents:
  - id: get-api-list
    intent: List APIs discovered in traffic
    question: Which APIs in my traffic are new and not yet protected?
  - id: get-api-details
    intent: Get details of a discovered API
    question: What are the details of one API discovered in my traffic?
  phrasing_ops: 2
  slug: akamai-discovered-apis-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Edge hostnames API from Akamai — 2 operation(s) for edge hostnames.
  name: Akamai Edge hostnames API
  phrasing_intents:
  - id: post-edgehostnames
    intent: Create an edge hostname
    question: How do I create a new edge hostname for a domain?
  - id: get-edgehostnames
    intent: List edge hostnames on a contract
    question: Which edge hostnames are available on my contract?
  - id: get-edgehostname
    intent: Check an edge hostname's status
    question: Has my new edge hostname finished being distributed?
  phrasing_ops: 3
  slug: akamai-edge-hostnames-api
- baseURL_template: https://{hostname}/edgekv/v1
  baseurl_source: spec_template
  description: The EdgeKV status API from Akamai — 1 operation(s) for edgekv status.
  name: Akamai EdgeKV status API
  phrasing_intents:
  - id: get-initialize
    intent: Check EdgeKV initialization status
    question: Has my EdgeKV namespace been initialized yet?
  - id: put-initialize
    intent: Initialize EdgeKV
    question: How do I initialize EdgeKV for the first time?
  phrasing_ops: 2
  slug: akamai-edgekv-status-api
- baseURL_template: https://{hostname}/edgeworkers/v1
  baseurl_source: spec_template
  description: The EdgeWorker IDs API from Akamai — 4 operation(s) for edgeworker ids.
  name: Akamai EdgeWorker IDs API
  phrasing_intents:
  - id: post-ids
    intent: Create an EdgeWorker ID
    question: How do I register a new EdgeWorker in a group?
  - id: get-ids
    intent: List EdgeWorker IDs
    question: Which EdgeWorker IDs exist in my account?
  - id: get-id
    intent: Get an EdgeWorker ID
    question: What group and resource tier is a given EdgeWorker ID on?
  - id: put-id
    intent: Rename or move an EdgeWorker
    question: Can I rename an existing EdgeWorker?
  - id: delete-id
    intent: Delete an EdgeWorker ID
    question: How do I delete an EdgeWorker I no longer use?
  - id: post-id-clone
    intent: Clone an EdgeWorker to a different tier
    question: How do I change an EdgeWorker's resource tier?
  - id: get-id-resource-tier
    intent: View an EdgeWorker's resource tier
    question: Which resource tier is an EdgeWorker on?
  phrasing_ops: 7
  slug: akamai-edgeworker-ids-api
- baseURL_template: https://{hostname}/sandbox-api/v1
  baseurl_source: spec_template
  description: The EdgeWorkers API from Akamai — 1 operation(s) for edgeworkers.
  name: Akamai EdgeWorkers API
  phrasing_intents:
  - id: get-sandbox-edgeworker
    intent: Download an EdgeWorker script bundle
    question: How do I download the script bundle of an EdgeWorker in a sandbox?
  - id: put-sandbox-edgeworker
    intent: Upload an EdgeWorker script bundle
    question: How do I upload a script bundle to an EdgeWorker in a sandbox?
  - id: delete-sandbox-edgeworker
    intent: Delete an EdgeWorker from a sandbox
    question: How do I delete an EdgeWorker from a sandbox?
  phrasing_ops: 3
  slug: akamai-edgeworkers-api
- baseURL_template: https://{hostname}/network-list/v2
  baseurl_source: spec_template
  description: The Elements API from Akamai — 1 operation(s) for elements.
  name: Akamai Elements API
  phrasing_intents:
  - id: put-network-list-elements
    intent: Add an element to a network list
    question: How do I add an IP address or country code to a network list?
  - id: delete-network-list-elements
    intent: Remove an element from a network list
    question: How do I remove a country code from a geo list?
  phrasing_ops: 2
  slug: akamai-elements-api
- baseURL_template: https://{hostname}/cps/v2
  baseurl_source: spec_template
  description: The Enrollments API from Akamai — 4 operation(s) for enrollments.
  name: Akamai Enrollments API
  phrasing_intents:
  - id: post-enrollment
    intent: Create a certificate enrollment
    question: How do I request a new certificate through CPS?
  - id: get-enrollments
    intent: List certificate enrollments
    question: Which certificate enrollments exist on my contract?
  - id: get-enrollment
    intent: Get a certificate enrollment
    question: What are the details of one certificate enrollment?
  - id: put-enrollment
    intent: Update an enrollment's certificate settings
    question: Can I change the certificate signing request on an enrollment?
  - id: delete-enrollment
    intent: Remove an enrollment
    question: Can I delete an enrollment that has a certificate deployed?
  - id: get-dv-history
    intent: View domain validation history
    question: What domain validation checks has an enrollment gone through?
  - id: get-history-certificates
    intent: View an enrollment's certificate history
    question: Which certificate versions has an enrollment had?
  phrasing_ops: 7
  slug: akamai-enrollments-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The Error responses API from Akamai — 2 operation(s) for error responses.
  name: Akamai Error responses API
  phrasing_intents:
  - id: get-error-response-setting
    intent: Get an endpoint's customizable error responses
    question: What error responses are customized on my endpoint version?
  - id: put-error-response-setting
    intent: Update custom error responses for an endpoint version
    question: How do I customize the message returned when a client sends an invalid API key?
  - id: get-error-responses-type
    intent: Get a customizable error response
    question: What does the customizable error response look like for a given type?
  - id: put-get-error-responses-type
    intent: Edit one customizable error response
    question: How do I change the status code of the API key forbidden error?
  phrasing_ops: 4
  slug: akamai-error-responses-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the evasive path match for your security configurations.
  name: Akamai Evasive path match API
  phrasing_intents:
  - id: get-evasive-path-match-per-config
    intent: Get evasive path match at config level
    question: Is evasive path matching turned on for my whole configuration?
  - id: put-evasive-path-match-per-config
    intent: Turn evasive path match on or off for a config
    question: How do I turn off evasive path matching for my whole configuration?
  - id: get-evasive-path-match
    intent: Get evasive path match for a policy
    question: Is evasive path matching on for one specific policy?
  - id: put-evasive-path-match
    intent: Turn evasive path match on or off for a policy
    question: How do I turn off evasive path matching for just one policy?
  phrasing_ops: 4
  slug: akamai-evasive-path-match-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Get a list of the failover hostnames in a security configuration.
  name: Akamai Failover hostnames API
  phrasing_intents:
  - id: get-failover-hostnames
    intent: List failover hostnames for a configuration
    question: Which hostnames are set as failover for a WAF configuration?
  phrasing_ops: 1
  slug: akamai-failover-hostnames-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage security configurations and their versions.
  name: Akamai General configuration settings API
  phrasing_intents:
  - id: post-config
    intent: Create a security configuration
    question: How do I create a new Web Application Protector configuration?
  - id: get-configs
    intent: List security configurations
    question: Which WAP and KSD security configurations do I have?
  - id: get-config
    intent: Get a security configuration
    question: What hostnames are protected by a given security configuration?
  - id: put-config
    intent: Rename a security configuration
    question: How do I rename an existing security configuration?
  - id: delete-config
    intent: Delete a security configuration
    question: How do I delete a security configuration I no longer use?
  - id: post-config-versions
    intent: Clone a configuration version
    question: How do I create a new version of a security configuration?
  - id: get-config-versions
    intent: List a configuration's versions
    question: What versions exist for one of my security configurations?
  - id: get-version-number
    intent: Get a configuration version's details
    question: What basic details are stored in a configuration version?
  phrasing_ops: 11
  slug: akamai-general-configuration-settings-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage security policies and their versions.
  name: Akamai General policy settings API
  phrasing_intents:
  - id: post-policy
    intent: Clone or create a security policy
    question: How do I clone an existing security policy into a config version?
  - id: get-policies
    intent: List security policies in a config version
    question: Which security policies are available in a version of my security configuration?
  - id: get-policy
    intent: Get a security policy
    question: What are the details of one security policy in a config version?
  - id: put-policy
    intent: Rename a security policy
    question: Can I rename an existing security policy?
  - id: delete-policy
    intent: Delete a security policy
    question: How do I delete a security policy I no longer use?
  phrasing_ops: 5
  slug: akamai-general-policy-settings-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Groups API from Akamai — 1 operation(s) for groups.
  name: Akamai Groups API
  phrasing_intents:
  - id: get-groups
    intent: List property groups
    question: Which groups exist in my Property Manager account?
  phrasing_ops: 1
  slug: akamai-groups-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The GZIP API from Akamai — 1 operation(s) for gzip.
  name: Akamai GZIP API
  phrasing_intents:
  - id: get-gzip-settings
    intent: Get GZIP compression settings for an endpoint version
    question: Is GZIP compression turned on for my endpoint version?
  - id: put-gzip-settings
    intent: Turn GZIP compression on or off for an endpoint version
    question: How do I turn on GZIP compression for an endpoint version?
  phrasing_ops: 2
  slug: akamai-gzip-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Hostname buckets API from Akamai — 3 operation(s) for hostname buckets.
  name: Akamai Hostname buckets API
  phrasing_intents:
  - id: get-property-hostname-activations
    intent: List hostname activations for a property
    question: Which hostnames in a property's bucket are activated on production and staging?
  - id: get-property-hostname-activation
    intent: Get one hostname activation
    question: What is the status of a single hostname activation?
  - id: delete-property-hostname-activations
    intent: Cancel a pending hostname activation
    question: How do I cancel a hostname activation that is still pending?
  - id: patch-property-hostnames
    intent: Add or remove hostnames from a bucket
    question: Can I add hostnames to a property's hostname bucket without bumping the version?
  phrasing_ops: 4
  slug: akamai-hostname-buckets-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Get the list of hostnames in an account with their current protections, activation statuses, and other summary information.
  name: Akamai Hostname coverage API
  phrasing_intents:
  - id: get-hostname-coverage
    intent: List hostnames and their protection status
    question: Which hostnames in my account are protected by Kona Site Defender?
  phrasing_ops: 1
  slug: akamai-hostname-coverage-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the hostnames in your configuration settings.
  name: Akamai Hostnames API
  phrasing_intents:
  - id: get-hostname-coverage-overlapping
    intent: List hostnames overlapping with the current version
    question: Which older configuration versions contain hostnames also in my current version?
  - id: get-selected-hostnames-per-policy
    intent: List hostnames selected by a security policy
    question: Which hostnames does a particular security policy select for protection?
  - id: put-selected-hostnames-per-config
    intent: Add or remove hostnames for a policy
    question: Can I add a single hostname to a policy without resending the whole list?
  - id: get-selectable-hostnames
    intent: List hostnames a config version can protect
    question: Which hostnames can a given configuration version protect?
  - id: get-selected-hostnames
    intent: List hostnames a config version selects for protection
    question: Which hostnames has my configuration version chosen as protected candidates?
  - id: put-selected-hostnames
    intent: Add or remove hostnames from a config version
    question: Can I add one hostname to my config version's selected list without resending everything?
  phrasing_ops: 6
  slug: akamai-hostnames-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the HTTP header log settings for security policies.
  name: Akamai HTTP header logs API
  phrasing_intents:
  - id: get-advanced-settings-logging
    intent: Get HTTP header logging settings for a config
    question: How do I see which HTTP headers are being logged across all policies in a configuration?
  - id: put-advanced-settings-logging
    intent: Change HTTP header logging for a config
    question: How do I stop logging cookies across every policy in a configuration?
  - id: get-policies-logging
    intent: Get HTTP header logging settings for a policy
    question: Which headers does one specific security policy log?
  - id: put-policies-logging
    intent: Control HTTP header logging per policy
    question: How do I log only certain HTTP headers for my Kona Site Defender policy?
  phrasing_ops: 4
  slug: akamai-http-header-logs-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Include activations API from Akamai — 2 operation(s) for include activations.
  name: Akamai Include activations API
  phrasing_intents:
  - id: post-include-activation
    intent: Activate or deactivate an include
    question: How do I activate a new version of an include on staging?
  - id: get-include-activations
    intent: List all activations of an include
    question: Which versions of an include are activated on production?
  - id: get-include-activation
    intent: Get an include activation's status
    question: Has my include activation gone live yet?
  - id: delete-include-activation
    intent: Cancel a pending include activation
    question: Can I cancel an include activation before it goes live?
  phrasing_ops: 4
  slug: akamai-include-activations-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Include version rules API from Akamai — 1 operation(s) for include version rules.
  name: Akamai Include version rules API
  phrasing_intents:
  - id: get-include-version-rules
    intent: Get an include's rule tree
    question: What does an include version's rule tree look like?
  - id: put-include-version-rules
    intent: Replace an include's rule tree
    question: How do I overwrite all the rules in an include version?
  - id: patch-include-version-rules
    intent: Modify an include's rule tree
    question: Can I change the rules inside an include without rescoping the whole include?
  - id: head-include-version-rules
    intent: Get an include's rule tree digest
    question: How do I get just the ETag of an include's rule tree?
  phrasing_ops: 4
  slug: akamai-include-version-rules-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Include versions API from Akamai — 5 operation(s) for include versions.
  name: Akamai Include versions API
  phrasing_intents:
  - id: post-include-versions
    intent: Create a new include version
    question: How do I create a new include version based on an existing one?
  - id: get-include-versions
    intent: List an include's versions
    question: What versions exist for an include?
  - id: get-latest-include-version
    intent: Get the latest include version
    question: What is the newest version of an include?
  - id: get-include-version
    intent: Get an include version's state
    question: Is a particular include version activated on staging or production?
  - id: get-include-available-behaviors
    intent: List behaviors available in an include
    question: Which behaviors can I apply in an include's rules?
  - id: get-include-available-criteria
    intent: List criteria available in an include
    question: Which criteria can I apply in an include's rules?
  phrasing_ops: 6
  slug: akamai-include-versions-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Includes API from Akamai — 4 operation(s) for includes.
  name: Akamai Includes API
  phrasing_intents:
  - id: post-includes
    intent: Create or clone an include file
    question: How do I create a new include file for a product?
  - id: get-includes
    intent: List include files available for a contract and group
    question: Which include files are available for my contract and group?
  - id: get-include-validation
    intent: Validate an include against a property version
    question: Is a given include valid against a property version?
  - id: get-include
    intent: Get an include file
    question: What type and rule format does a particular include have?
  - id: delete-include
    intent: Remove an include file
    question: How do I delete an include I no longer need?
  - id: get-include-parents
    intent: List properties that reference an include
    question: Which properties currently use a given include?
  phrasing_ops: 6
  slug: akamai-includes-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage which network lists are used in the IP/Geo Firewall settings. If you want to add or remove IP addresses from the network lists, use the Network Lists API.
  name: Akamai IP/Geo Firewall settings API
  phrasing_intents:
  - id: get-policy-ip-geo-firewall
    intent: Get a security policy's IP/Geo firewall settings
    question: Which network lists are blocked or allowed in my IP/Geo firewall?
  - id: put-policy-ip-geo-firewall
    intent: Change a security policy's IP/Geo firewall settings
    question: How do I block all traffic except certain allowed IPs in a security policy?
  phrasing_ops: 2
  slug: akamai-ip-geo-firewall-settings-api
- baseURL_template: https://{hostname}/edgekv/v1
  baseurl_source: spec_template
  description: The Items API from Akamai — 2 operation(s) for items.
  name: Akamai Items API
  phrasing_intents:
  - id: get-group-items
    intent: List items in an EdgeKV group
    question: How do I list all the key-value pairs stored in an EdgeKV group?
  - id: get-item
    intent: Read one EdgeKV item
    question: How do I read the value of a single key in EdgeKV?
  - id: put-item
    intent: Create or update an EdgeKV item
    question: How do I store a key-value pair in EdgeKV?
  - id: delete-item
    intent: Mark an EdgeKV item for deletion
    question: How do I delete a key from EdgeKV?
  phrasing_ops: 4
  slug: akamai-items-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: The JA4 Client TLS Fingerprint API from Akamai — 1 operation(s) for ja4 client tls fingerprint.
  name: Akamai JA4 Client TLS Fingerprint API
  phrasing_intents:
  - id: get-ja4-fingerprint-settings
    intent: Get JA4 fingerprint settings
    question: What JA4 fingerprint settings are configured for my WAF config?
  - id: put-ja4-fingerprint-settings
    intent: Set JA4 fingerprint header names
    question: Can I change which header holds the JA4 fingerprint details?
  phrasing_ops: 2
  slug: akamai-ja4-client-tls-fingerprint-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The JWT API from Akamai — 1 operation(s) for jwt.
  name: Akamai JWT API
  phrasing_intents:
  - id: get-jwt-settings
    intent: Get JWT validation settings for an endpoint version
    question: What JWT validation settings are configured for one version of my endpoint?
  - id: put-jwt-settings
    intent: Edit JWT validation settings for an endpoint version
    question: How do I turn JWT validation on for an endpoint version?
  phrasing_ops: 2
  slug: akamai-jwt-api
- baseURL_template: https://{hostname}/edgeworkers/v1
  baseurl_source: spec_template
  description: The Limits API from Akamai — 1 operation(s) for limits.
  name: Akamai Limits API
  phrasing_intents:
  - id: get-limits
    intent: List EdgeWorkers limits
    question: How many EdgeWorkers IDs can I deploy?
  phrasing_ops: 1
  slug: akamai-limits-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the actions taken by your malware policies.
  name: Akamai Malware policy actions API
  phrasing_intents:
  - id: get-malware-policies-actions
    intent: List malware policy actions
    question: What actions does each malware policy take when malware is detected?
  - id: put-malware-policy-action
    intent: Change a malware policy's action
    question: How do I make a malware policy deny files instead of just alerting?
  phrasing_ops: 2
  slug: akamai-malware-policy-actions-api
- baseURL_template: https://{hostname}/siteshield/v1
  baseurl_source: spec_template
  description: Manage your Site Shield maps.
  name: Akamai Maps API
  phrasing_intents:
  - id: get-maps
    intent: List Site Shield maps
    question: Which Site Shield maps exist in my account?
  - id: get-map
    intent: Get a Site Shield map
    question: What firewall addresses does a Site Shield map use?
  - id: post-map-acknowledge
    intent: Acknowledge a Site Shield firewall update
    question: How do I confirm a proposed firewall update for a map?
  phrasing_ops: 3
  slug: akamai-maps-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your match targets, which define which security policy applies to an API, hostname, or path.
  name: Akamai Match targets API
  phrasing_intents:
  - id: get-coverage-match-targets
    intent: List API and website match targets for a hostname
    question: Which APIs and websites are protected by a given hostname?
  - id: post-match-targets
    intent: Create a website or API match target
    question: How do I protect a new website or API with a match target?
  - id: get-match-targets
    intent: List match targets in a config version
    question: What match targets are defined in a security config version?
  - id: put-match-targets-sequence
    intent: Reorder website or API match targets
    question: How do I change the order of website match targets?
  - id: get-match-target
    intent: Get one match target
    question: What hosts and file paths does a specific match target cover?
  - id: put-match-target
    intent: Update a match target
    question: How do I change the hostnames a match target protects?
  - id: delete-match-target
    intent: Delete a security match target
    question: How do I remove a match target from a configuration version?
  phrasing_ops: 7
  slug: akamai-match-targets-api
- baseURL_template: https://{hostname}/edgekv/v1
  baseurl_source: spec_template
  description: The Namespaces API from Akamai — 5 operation(s) for namespaces.
  name: Akamai Namespaces API
  phrasing_intents:
  - id: put-auth-database
    intent: Modify the default data access policy
    question: How do I change the default data access policy for new EdgeKV namespaces?
  - id: put-reauthorize-namespace
    intent: Reauthorize an EdgeKV namespace to a group
    question: How do I move an existing EdgeKV namespace to a different access group?
  - id: post-namespace
    intent: Create an EdgeKV namespace
    question: How do I create a new EdgeKV namespace for staging and production?
  - id: get-namespaces
    intent: List EdgeKV namespaces
    question: What EdgeKV namespaces exist on my account?
  - id: get-namespace
    intent: Get an EdgeKV namespace's details
    question: What are the details of a specific EdgeKV namespace?
  - id: put-namespace
    intent: Update an EdgeKV namespace's retention period
    question: How do I change how long data stays in an existing EdgeKV namespace?
  - id: get-namespace-groups
    intent: List groups within an EdgeKV namespace
    question: Which group identifiers have been created for a namespace?
  phrasing_ops: 7
  slug: akamai-namespaces-api
- baseURL_template: https://{hostname}/network-list/v2
  baseurl_source: spec_template
  description: The Network lists API from Akamai — 4 operation(s) for network lists.
  name: Akamai Network lists API
  phrasing_intents:
  - id: post-network-lists
    intent: Create a network list
    question: How do I create a list of IP addresses or country codes?
  - id: get-network-lists
    intent: List network lists
    question: Which IP and geo network lists do I have access to?
  - id: get-network-list
    intent: Get a network list
    question: What elements are in one of my network lists?
  - id: put-network-list
    intent: Replace a network list's elements
    question: How do I overwrite all the elements in a network list?
  - id: delete-network-list
    intent: Delete a network list
    question: How do I remove a network list I no longer need?
  - id: post-network-list-append
    intent: Append elements to a network list
    question: How do I add more IP addresses to an existing network list?
  - id: put-network-list-details
    intent: Rename or redescribe a network list
    question: How do I rename a network list?
  phrasing_ops: 7
  slug: akamai-network-lists-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your onboardings' activations, and the activation history for each onboarding.
  name: 'Akamai Onboarding: Activations and status API'
  phrasing_intents:
  - id: post-onboarding-activation
    intent: Activate an application security onboarding
    question: How do I activate an App & API Protector onboarding on staging?
  - id: get-onboarding-activation-status
    intent: Check an application security activation
    question: Has my App & API Protector activation finished?
  phrasing_ops: 2
  slug: akamai-onboarding-activations-and-status-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage onboardings and their settings.
  name: 'Akamai Onboarding: Creation and settings API'
  phrasing_intents:
  - id: post-onboarding
    intent: Create an application security onboarding
    question: How do I onboard hostnames for App & API Protector?
  - id: get-onboardings
    intent: List application security onboardings
    question: Which hostnames are onboarded for App & API Protector?
  - id: get-onboarding
    intent: Get an application security onboarding
    question: What are the details of one onboarding?
  - id: delete-onboarding
    intent: Delete an application security onboarding
    question: How do I delete an onboarding that's still activating?
  - id: get-onboarding-settings
    intent: Get an onboarding's settings
    question: What delivery, certificate and security settings does an onboarding use?
  - id: put-onboarding-settings
    intent: Modify an onboarding's settings
    question: Can I change the certificate settings of an onboarding after it's created?
  phrasing_ops: 6
  slug: akamai-onboarding-creation-and-settings-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your post-activation validations and CNAME your hostnames to Akamai in order to go live.
  name: 'Akamai Onboarding: Post-activation validation API'
  phrasing_intents:
  - id: get-onboarding-certificate-validation
    intent: List certificate validation challenges
    question: What DNS TXT record do I need to add to validate my certificate?
  - id: post-onboarding-certificate-validation
    intent: Validate a certificate's DNS record
    question: How do I confirm my certificate TXT record is correct?
  - id: get-onboarding-cname-records
    intent: List CNAME records to point to Akamai
    question: Which CNAME records should I point my hostnames to?
  - id: post-validate-onboarding-cname-records
    intent: Validate CNAME records for traffic
    question: How do I confirm my CNAME records are ready to serve traffic?
  - id: get-onboarding-domain-validation
    intent: List domain validation challenges
    question: What TXT or CNAME record do I need to add to validate my domain?
  - id: post-onboarding-domain-validation
    intent: Validate domain validation challenges
    question: How do I confirm my domain validation record is correct?
  - id: get-onboarding-origin-validation
    intent: List origin hostname DNS records
    question: What A records should I create for my origin hostname?
  - id: post-skip-onboarding-origin-validation
    intent: Skip origin DNS validation
    question: Can I skip origin DNS validation if I changed my origin values outside onboarding?
  phrasing_ops: 9
  slug: akamai-onboarding-post-activation-validation-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The Personally identifiable information API from Akamai — 6 operation(s) for personally identifiable information.
  name: Akamai Personally identifiable information API
  phrasing_intents:
  - id: get-endpoint-version-piis
    intent: List PII parameters for an endpoint version
    question: Which parameters on my endpoint version contain personally identifiable information?
  - id: post-endpoint-version-piis-parameter
    intent: Add or update a PII parameter on an endpoint version
    question: How do I mark a parameter on my endpoint as containing PII?
  - id: post-endpoint-version-pii-settings
    intent: Set PII inspection constraints for an endpoint version
    question: How do I tell the network where to look for PII in my endpoint payloads?
  - id: get-endpoint-version-pii-settings
    intent: Get PII inspection settings for an endpoint version
    question: What inspection scope and constraints are set for PII on an endpoint version?
  - id: post-endpoint-version-pii-status-from-register-form
    intent: Change PII status for an endpoint version
    question: How do I change the status of PII found by the network on an endpoint version?
  - id: delete-endpoint-version-pii
    intent: Remove PII from an endpoint version
    question: How do I remove a PII object from my endpoint definition for one version?
  - id: patch-endpoint-version-pii-status
    intent: Patch PII status for an endpoint version
    question: How do I patch the status of a single PII object on an endpoint version?
  phrasing_ops: 7
  slug: akamai-personally-identifiable-information-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage settings for Personally Identifiable Information (PII) learning. With this feature, the network discovers PII on your behalf.
  name: Akamai PII learning API
  phrasing_intents:
  - id: get-advanced-settings-pii-learning
    intent: Get PII learning settings for a config
    question: Is PII learning enabled for my security configuration?
  - id: put-advanced-settings-pii-learning
    intent: Enable or disable PII learning for a config
    question: How do I turn on PII learning for an API definition?
  phrasing_ops: 2
  slug: akamai-pii-learning-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the Pragma header settings for your security policies.
  name: Akamai Pragma settings API
  phrasing_intents:
  - id: get-advanced-settings-pragma-header
    intent: Get Pragma header settings for a config
    question: Which Pragma header conditions are excluded in my security configuration?
  - id: put-advanced-settings-pragma-header
    intent: Set Pragma header settings for a config
    question: How do I stop the Pragma header being stripped in my security configuration?
  - id: get-policies-pragma-header
    intent: Get Pragma header settings for a policy
    question: What Pragma conditions are excluded in one security policy?
  - id: put-policies-pragma-header
    intent: Set Pragma header settings for a policy
    question: How do I stop the Pragma header from being stripped in one policy?
  phrasing_ops: 4
  slug: akamai-pragma-settings-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your prefetch request protections. When enabled, your application firewall rules inspect internal requests, which are those between your origin and Akamai's servers, for the file types you spec
  name: Akamai Prefetch requests API
  phrasing_intents:
  - id: get-advanced-settings-prefetch
    intent: Get prefetch request settings
    question: Which file extensions are prefetch requests enabled for in my config?
  - id: put-advanced-settings-prefetch
    intent: Configure prefetch requests
    question: How do I enable prefetch requests for certain file extensions?
  phrasing_ops: 2
  slug: akamai-prefetch-requests-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Property activations API from Akamai — 2 operation(s) for property activations.
  name: Akamai Property activations API
  phrasing_intents:
  - id: post-property-activations
    intent: Activate or deactivate a property
    question: How do I push a new property version live across Akamai's network?
  - id: get-property-activations
    intent: List a property's activations
    question: Which production and staging activations exist for my property?
  - id: get-property-activation
    intent: Get a property activation
    question: What is the status of a property activation I launched?
  - id: delete-property-activation
    intent: Cancel a pending property activation
    question: How do I cancel a property activation that is still pending?
  phrasing_ops: 4
  slug: akamai-property-activations-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Property hostnames API from Akamai — 3 operation(s) for property hostnames.
  name: Akamai Property hostnames API
  phrasing_intents:
  - id: get-hostnames
    intent: List active hostnames across all properties
    question: Which hostnames are active across all my properties?
  - id: post-certificate-challenges
    intent: Generate domain validation challenges for hostnames
    question: How do I get the CNAME records needed to validate a certificate for my hostnames?
  - id: get-hostname-audit-history
    intent: Get the change history of a hostname
    question: Who changed a hostname and when?
  phrasing_ops: 3
  slug: akamai-property-hostnames-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Property version hostnames API from Akamai — 1 operation(s) for property version hostnames.
  name: Akamai Property version hostnames API
  phrasing_intents:
  - id: get-property-version-hostnames
    intent: List hostnames handled by a property version
    question: Which hostnames are served by the rules in a given property version?
  - id: put-property-version-hostnames
    intent: Replace the hostnames of a property version
    question: How do I replace all hostnames on a property version at once?
  - id: patch-property-version-hostnames
    intent: Add or remove hostnames on a property version
    question: How do I add a new hostname to a property version without replacing the others?
  phrasing_ops: 3
  slug: akamai-property-version-hostnames-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Property version includes API from Akamai — 1 operation(s) for property version includes.
  name: Akamai Property version includes API
  phrasing_intents:
  - id: get-property-version-includes
    intent: List includes in a property version
    question: Which includes does a property version reference in its rule tree?
  phrasing_ops: 1
  slug: akamai-property-version-includes-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Property version rules API from Akamai — 1 operation(s) for property version rules.
  name: Akamai Property version rules API
  phrasing_intents:
  - id: get-property-version-rules
    intent: Get a property version's rule tree
    question: What does a property version's rule tree look like?
  - id: put-property-version-rules
    intent: Replace a property version's rule tree
    question: How do I overwrite a property version's entire rule tree?
  - id: patch-property-version-rules
    intent: Patch a property's rule tree
    question: Can I change a few rules in a property version with a JSON patch?
  - id: head-property-version-rules
    intent: Get a property version's rule tree digest
    question: How do I get just the ETag of a property version's rule tree?
  phrasing_ops: 4
  slug: akamai-property-version-rules-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Property versions API from Akamai — 5 operation(s) for property versions.
  name: Akamai Property versions API
  phrasing_intents:
  - id: post-property-versions
    intent: Create a new property version
    question: How do I create a new version of a property based on an existing one?
  - id: get-property-versions
    intent: List a property's versions
    question: What versions exist for my property, and which networks are they active on?
  - id: get-latest-property-version
    intent: Get the latest property version
    question: What is the newest version of my property?
  - id: get-property-version
    intent: Get a property version's state
    question: Is a specific property version activated on staging or production?
  - id: get-available-behaviors
    intent: List behaviors available in a version
    question: Which behaviors can I apply in a property version's rules?
  - id: get-available-criteria
    intent: List criteria available in a version
    question: Which criteria can I use to match requests in a property version?
  phrasing_ops: 6
  slug: akamai-property-versions-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: 'Manage various security policy protections. These settings enable or disable each protection on your policy. However, you set the protections themselves in their corresponding operations available in '
  name: Akamai Protections API
  phrasing_intents:
  - id: get-policy-protections
    intent: List protections on a security policy
    question: Which protections are enabled in my security policy?
  - id: put-policy-protections
    intent: Enable protections on a security policy
    question: How do I turn on malware scanning for a policy?
  phrasing_ops: 2
  slug: akamai-protections-api
- baseURL_template: https://{hostname}/ccu/v3
  baseurl_source: spec_template
  description: Groups operations that let you control rate limits.
  name: Akamai Rate limits API
  phrasing_intents:
  - id: post-rate-limit-status
    intent: Check Fast Purge rate and object limits
    question: How many Fast Purge requests and objects are left on my account?
  phrasing_ops: 1
  slug: akamai-rate-limits-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage rate policy actions, which are the actions each policy takes when conditions are met.
  name: Akamai Rate policy actions API
  phrasing_intents:
  - id: get-rate-policies-actions
    intent: List rate policy actions
    question: Which actions does each rate policy take when conditions are met?
  - id: put-rate-policy-action
    intent: Change a rate policy's actions
    question: How do I change the action a rate policy takes on an IPv4 address?
  phrasing_ops: 2
  slug: akamai-rate-policy-actions-api
- baseURL_template: https://{hostname}/cprg/v1
  baseurl_source: spec_template
  description: The Reporting groups API from Akamai — 2 operation(s) for reporting groups.
  name: Akamai Reporting groups API
  phrasing_intents:
  - id: post-reporting-groups
    intent: Create a reporting group
    question: How do I group contracts and CP codes for reporting?
  - id: get-reporting-groups
    intent: List reporting groups
    question: Which reporting groups are available for my account?
  - id: get-reporting-group
    intent: Get a reporting group
    question: What contracts and CP codes are in a reporting group?
  - id: put-reporting-group
    intent: Update a reporting group
    question: Can I rename a reporting group or change its CP codes?
  - id: delete-reporting-group
    intent: Delete a reporting group
    question: How do I remove a reporting group?
  phrasing_ops: 5
  slug: akamai-reporting-groups-api
- baseURL_template: https://{hostname}/edgeworkers/v1
  baseurl_source: spec_template
  description: The Reports API from Akamai — 2 operation(s) for reports.
  name: Akamai Reports API
  phrasing_intents:
  - id: get-reports
    intent: List EdgeWorker reports
    question: Which EdgeWorker reports are available for my account?
  - id: get-report
    intent: Get an EdgeWorker report
    question: How do I view the details of one EdgeWorker report?
  phrasing_ops: 2
  slug: akamai-reports-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: If using Kona Site Defender, manage the reputation analysis settings.
  name: Akamai Reputation analysis API
  phrasing_intents:
  - id: get-reputation-analysis
    intent: Get reputation analysis settings
    question: How do I see the reputation analysis settings for a Kona Site Defender policy?
  - id: put-reputation-analysis
    intent: Toggle reputation analysis headers
    question: How do I send client reputation details to my origin server?
  phrasing_ops: 2
  slug: akamai-reputation-analysis-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage limits for the maximum request body size allowed.
  name: Akamai Request body inspection limits API
  phrasing_intents:
  - id: get-policies-request-body
    intent: Get request body inspection limits for a policy
    question: What is the request body inspection limit set on my security policy?
  - id: put-policies-request-body
    intent: Change a policy's request body inspection limit
    question: How do I raise the request body inspection limit for a security policy?
  phrasing_ops: 2
  slug: akamai-request-body-inspection-limits-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage a security configuration's inspection limit settings for request bodies.
  name: Akamai Request body size API
  phrasing_intents:
  - id: get-advanced-settings-request-body
    intent: Get the request body inspection limit
    question: What is the maximum request body size my WAF configuration inspects?
  - id: put-advanced-settings-request-body
    intent: Change the request body inspection limit
    question: How do I make WAF inspect larger request bodies?
  phrasing_ops: 2
  slug: akamai-request-body-size-api
- baseURL_template: https://{hostname}/edgeworkers/v1
  baseurl_source: spec_template
  description: The Resource tiers API from Akamai — 1 operation(s) for resource tiers.
  name: Akamai Resource tiers API
  phrasing_intents:
  - id: get-resource-tiers
    intent: List EdgeWorker resource tiers
    question: What resource consumption limits can I set for an EdgeWorker?
  phrasing_ops: 1
  slug: akamai-resource-tiers-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The Resources API from Akamai — 3 operation(s) for resources.
  name: Akamai Resources API
  phrasing_intents:
  - id: post-resource
    intent: Create a resource on an endpoint version
    question: How do I add a new resource path to an endpoint version?
  - id: get-endpoint-version-resources
    intent: List resources on an endpoint version
    question: Which resources are assigned to a staging or production endpoint version?
  - id: get-version-details
    intent: Get an endpoint version's details
    question: What methods and parameters does an endpoint version expose?
  - id: get-endpoint-version-resource
    intent: Get a resource on an endpoint version
    question: How do I look up one resource on an endpoint version?
  - id: put-version-resource
    intent: Edit a resource on an endpoint version
    question: How do I change the methods or parameters of an endpoint resource?
  - id: delete-endpoint-version-resource
    intent: Delete a resource from an endpoint version
    question: How do I remove a resource from an endpoint version?
  phrasing_ops: 6
  slug: akamai-resources-api
- baseURL_template: https://{hostname}/edgeworkers/v1
  baseurl_source: spec_template
  description: The Revisions API from Akamai — 8 operation(s) for revisions.
  name: Akamai Revisions API
  phrasing_intents:
  - id: get-revisions
    intent: List an EdgeWorker's revisions
    question: Which revisions exist for my EdgeWorker?
  - id: post-revision-activations
    intent: Reactivate a previously active revision
    question: How do I bring back a revision that was previously active?
  - id: get-revision-activations
    intent: List an EdgeWorker revision's activations
    question: Which activations exist for a revision of my EdgeWorker?
  - id: get-revision
    intent: Get an EdgeWorker revision
    question: What are the details of a specific EdgeWorker revision?
  - id: get-revision-bom
    intent: Get an EdgeWorker revision's Bill of Materials
    question: Which dependencies make up a revision of my EdgeWorker?
  - id: post-revision-compare
    intent: Compare two EdgeWorker revisions
    question: How do I see the dependency differences between two revisions of my EdgeWorker?
  - id: get-revision-content
    intent: Download an EdgeWorker revision's code bundle
    question: How do I download the combined code bundle of a revision?
  - id: post-revision-pin
    intent: Pin an active EdgeWorker revision
    question: How do I stop an EdgeWorker revision from changing dynamically?
  phrasing_ops: 9
  slug: akamai-revisions-api
- baseURL_template: https://{hostname}/sandbox-api/v1
  baseurl_source: spec_template
  description: The Rotate JWT API from Akamai — 1 operation(s) for rotate jwt.
  name: Akamai Rotate JWT API
  phrasing_intents:
  - id: post-sandbox-rotate-jwt
    intent: Rotate a sandbox's JWT
    question: How do I rotate a sandbox's JWT so developers lose access to the old one?
  phrasing_ops: 1
  slug: akamai-rotate-jwt-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The Routing API from Akamai — 1 operation(s) for routing.
  name: Akamai Routing API
  phrasing_intents:
  - id: get-routing-settings
    intent: Get an endpoint version's routing settings
    question: What routing, forwarding and SureRoute settings are configured on an endpoint version?
  - id: put-routing-settings
    intent: Update an endpoint version's routing settings
    question: How do I change the routing rules on an endpoint version?
  phrasing_ops: 2
  slug: akamai-routing-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Rule formats API from Akamai — 1 operation(s) for rule formats.
  name: Akamai Rule formats API
  phrasing_intents:
  - id: get-rule-formats
    intent: List available rule formats
    question: Which rule formats can I use for my property's rules?
  phrasing_ops: 1
  slug: akamai-rule-formats-api
- baseURL_template: https://{hostname}/sandbox-api/v1
  baseurl_source: spec_template
  description: The Sandboxes API from Akamai — 3 operation(s) for sandboxes.
  name: Akamai Sandboxes API
  slug: akamai-sandboxes-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Schemas API from Akamai — 2 operation(s) for schemas.
  name: Akamai Schemas API
  phrasing_intents:
  - id: get-schemas-product-rule-format
    intent: Get a product's rule format schema
    question: What JSON schema does a product's rule format use for validating a rule tree?
  - id: get-schemas-request-filename
    intent: Get a request schema by filename
    question: Where do I find the schema for a specific request type?
  phrasing_ops: 2
  slug: akamai-schemas-api
- baseURL_template: https://{hostname}/papi/v1
  baseurl_source: spec_template
  description: The Search API from Akamai — 1 operation(s) for search.
  name: Akamai Search API
  phrasing_intents:
  - id: post-search-find-by-value
    intent: Search properties or includes by name
    question: Which property versions use a given include by name?
  phrasing_ops: 1
  slug: akamai-search-api
- baseURL_template: https://{hostname}/edgeworkers/v1
  baseurl_source: spec_template
  description: The Secure tokens API from Akamai — 2 operation(s) for secure tokens.
  name: Akamai Secure tokens API
  phrasing_intents:
  - id: post-secure-token
    intent: Create a secure token for EdgeWorkers debug headers
    question: How do I get a JWT to enable enhanced debug headers for EdgeWorkers?
  - id: get-secure-token
    intent: Get a deprecated secure token for EdgeWorkers
    question: Is the older secure token endpoint still supported?
  phrasing_ops: 2
  slug: akamai-secure-tokens-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the attack groups and rules that you're currently evaluating for your security policies.
  name: 'Akamai Security policy: Conditions and exceptions API'
  phrasing_intents:
  - id: get-eval-group-condition-exception
    intent: List exceptions for an attack group
    question: Which requests are already excluded from an attack group evaluation?
  - id: put-eval-group-condition-exception
    intent: Update exceptions for an attack group
    question: Can I change the exceptions on an attack group?
  - id: get-condition-exception
    intent: List conditions and exceptions for an evaluation rule
    question: What conditions and exceptions apply to a rule I'm evaluating?
  - id: put-condition-exception
    intent: Update conditions and exceptions for an evaluation rule
    question: How do I change the conditions or exceptions on an evaluation rule?
  phrasing_ops: 4
  slug: akamai-security-policy-conditions-and-exceptions-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the attack groups that you're evaluating for your security configurations and policies.
  name: 'Akamai Security policy: Evaluation attack groups API'
  phrasing_intents:
  - id: get-policy-eval-groups
    intent: List evaluation attack groups
    question: Which attack groups trigger evaluation and what actions do they take?
  - id: get-policy-eval-group
    intent: Get an evaluation attack group's action
    question: What action does one evaluation attack group take when triggered?
  - id: put-eval-group
    intent: Change an evaluation attack group's action
    question: How do I block requests that trigger an evaluation attack group?
  phrasing_ops: 3
  slug: akamai-security-policy-evaluation-attack-groups-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage hostnames you're currently evaluating for security policies.
  name: 'Akamai Security policy: Evaluation hostnames API'
  phrasing_intents:
  - id: get-eval-hostnames
    intent: List hostnames in evaluation mode
    question: Which hostnames are currently in evaluation mode for my security policy?
  - id: put-eval-hostnames
    intent: Change evaluation hostnames
    question: How do I add or remove hostnames from evaluation mode?
  - id: put-protect-eval-hostnames-per-policy
    intent: Move evaluation hostnames to active protection
    question: How do I move evaluation hostnames into active protection?
  phrasing_ops: 3
  slug: akamai-security-policy-evaluation-hostnames-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Set the evaluation mode for your security policies. This mode runs concurrently with your existing Web Application Firewall Rule settings and records how the rules would respond if applied to live tra
  name: 'Akamai Security policy: Evaluation mode API'
  phrasing_intents:
  - id: post-policy-eval
    intent: Start or stop evaluation mode for a security policy
    question: How do I test new WAF rules without turning them on?
  phrasing_ops: 1
  slug: akamai-security-policy-evaluation-mode-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the penalty box settings that you're evaluating for your security policies.
  name: 'Akamai Security policy: Evaluation penalty box API'
  phrasing_intents:
  - id: get-eval-policy-penalty-box
    intent: Get a policy's evaluation penalty box
    question: Is the penalty box enabled on my security policy in evaluation mode?
  - id: put-eval-policy-penalty-box
    intent: Change a policy's evaluation penalty box
    question: How do I stop the penalty box from denying requests in evaluation mode?
  phrasing_ops: 2
  slug: akamai-security-policy-evaluation-penalty-box-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the rules you're currently evaluating for security policies.
  name: 'Akamai Security policy: Evaluation rules API'
  phrasing_intents:
  - id: get-policy-eval-rules
    intent: List a security policy's evaluation rules
    question: Which rules can I evaluate against a security policy?
  - id: get-policy-eval-rule
    intent: Get one evaluation rule's action
    question: What action does a specific evaluation rule take?
  - id: put-policy-eval-rule
    intent: Change an evaluation rule's action
    question: How do I block requests that match a specific rule?
  phrasing_ops: 3
  slug: akamai-security-policy-evaluation-rules-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your custom deny actions for security configurations and policies. Custom deny actions let you serve error messages, pages, and responses that meet your organization's unique needs.
  name: 'Akamai Shared resources: Custom deny actions API'
  phrasing_intents:
  - id: post-custom-deny
    intent: Create a custom deny action
    question: How do I block a request pattern with a custom deny action?
  - id: get-custom-deny-actions
    intent: List custom deny actions
    question: Which custom deny actions are configured in a security version?
  - id: get-custom-deny-action
    intent: Get a custom deny action
    question: What parameters does a specific custom deny action use?
  - id: put-custom-deny
    intent: Update a custom deny action
    question: How do I change the parameters of an existing custom deny action?
  - id: delete-custom-deny
    intent: Delete a custom deny action
    question: How do I remove a custom deny action from a security version?
  phrasing_ops: 5
  slug: akamai-shared-resources-custom-deny-actions-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your custom rules for security configurations and policies.
  name: 'Akamai Shared resources: Custom rules API'
  phrasing_intents:
  - id: post-config-custom-rules
    intent: Create a custom rule
    question: How do I add a new custom rule to a security config?
  - id: get-configs-custom-rules
    intent: List custom rules in a security config
    question: Which custom rules are defined in my security configuration?
  - id: get-config-custom-rule
    intent: Get a custom rule
    question: What conditions and action does one custom rule use?
  - id: put-config-custom-rule
    intent: Update a custom rule
    question: Can I change the conditions of an existing custom rule?
  - id: delete-config-custom-rule
    intent: Delete a custom rule
    question: Can I delete a custom rule that is still activated?
  - id: post-config-custom-rules-usage
    intent: See which policies use custom rules
    question: Which security policies use a given custom rule?
  phrasing_ops: 6
  slug: akamai-shared-resources-custom-rules-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your malware policies.
  name: 'Akamai Shared resources: Malware policies API'
  phrasing_intents:
  - id: post-malware-policies
    intent: Create a malware policy
    question: How do I block malware downloads for certain file types on my hostnames?
  - id: get-malware-policies
    intent: List malware policies in a config version
    question: Which malware policies are configured for a security config version?
  - id: get-malware-policy-content-types
    intent: List supported malware policy content types
    question: What content types and encodings can malware policies match?
  - id: get-malware-policy
    intent: Get a malware policy
    question: What hostnames and paths does a specific malware policy cover?
  - id: put-malware-policy
    intent: Update a malware policy
    question: Can I change the hostnames or paths a malware policy applies to?
  - id: delete-malware-policy
    intent: Delete a malware policy
    question: How do I remove a malware policy I no longer use?
  phrasing_ops: 6
  slug: akamai-shared-resources-malware-policies-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage rate policies for security configurations.
  name: 'Akamai Shared resources: Rate policies API'
  phrasing_intents:
  - id: post-rate-policies
    intent: Create a rate-limiting policy
    question: How do I limit how many requests a client can send to my site?
  - id: get-rate-policies
    intent: List rate-limiting policies in a config version
    question: Which rate-limiting policies are configured for a version of my security config?
  - id: get-rate-policy
    intent: Get one rate-limiting policy
    question: What thresholds and match conditions does a specific rate policy use?
  - id: put-rate-policy
    intent: Update a rate-limiting policy
    question: Can I raise the average threshold on an existing rate policy?
  - id: delete-rate-policy
    intent: Delete a rate-limiting policy
    question: How do I remove a rate policy I no longer use?
  - id: put-rate-policy-evaluation
    intent: Apply or discard a rate policy evaluation
    question: Can I apply a rate policy evaluation to my config version?
  phrasing_ops: 6
  slug: akamai-shared-resources-rate-policies-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your reputation profiles. Reputation protections identify potentially malicious IP addresses, scoring them based on prior interactions with other Akamai customers.
  name: 'Akamai Shared resources: Reputation profiles API'
  phrasing_intents:
  - id: post-reputation-profiles
    intent: Create a reputation profile
    question: How do I block web scrapers by reputation?
  - id: get-reputation-profiles
    intent: List reputation profiles for a config version
    question: Which reputation profiles are configured on a Kona Site Defender version?
  - id: get-reputation-profile
    intent: Get a reputation profile
    question: What threshold and context does one reputation profile use?
  - id: put-reputation-profile
    intent: Modify a reputation profile
    question: Can I raise the threshold on an existing reputation profile?
  - id: delete-reputation-profile
    intent: Delete a reputation profile
    question: How do I remove a reputation profile I no longer use?
  phrasing_ops: 5
  slug: akamai-shared-resources-reputation-profiles-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage SIEM settings for your security configurations.
  name: Akamai SIEM settings API
  phrasing_intents:
  - id: get-siem
    intent: Get SIEM settings for a configuration version
    question: What SIEM settings are configured for a specific version of my security configuration?
  - id: put-siem
    intent: Enable or modify SIEM settings for a config version
    question: How do I turn on SIEM for all policies in a config version?
  - id: get-siem-definitions
    intent: List available SIEM versions
    question: Which SIEM versions are available for my security configuration?
  phrasing_ops: 3
  slug: akamai-siem-settings-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your slow POST protection settings for your security policies.
  name: Akamai Slow POST protections API
  phrasing_intents:
  - id: get-policy-slow-post
    intent: Get slow POST protection settings
    question: How long can a POST body take before it gets blocked?
  - id: put-policy-slow-post
    intent: Set slow POST protection settings
    question: How do I block POSTs that send data too slowly?
  phrasing_ops: 2
  slug: akamai-slow-post-protections-api
- baseURL_template: https://{hostname}/ccu/v3
  baseurl_source: spec_template
  description: Purge by URL or by Akamai resource locator (ARL).
  name: Akamai URL/ARL API
  phrasing_intents:
  - id: post-delete-url
    intent: Delete cached content by URL or ARL
    question: How do I delete a cached image so it's fetched fresh from my origin?
  - id: post-invalidate-url
    intent: Invalidate cached content by URL or ARL
    question: What's the recommended way to make Akamai serve a newer version of a cached page?
  phrasing_ops: 2
  slug: akamai-url-arl-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your URL protection policies.
  name: Akamai URL protection policies API
  phrasing_intents:
  - id: post-url-protection-policies
    intent: Create a URL protection policy
    question: How do I rate-limit requests to a specific path on my site?
  - id: get-url-protection-policies
    intent: List URL protection policies
    question: Which URL protection policies are configured for a security config version?
  - id: get-url-protection-policy
    intent: Get a URL protection policy
    question: What rate limit and bypass settings does one URL protection policy have?
  - id: put-url-protection-policy
    intent: Modify a URL protection policy
    question: How do I raise the rate limit on an existing path protection policy?
  - id: delete-url-protection-policy
    intent: Remove a URL protection policy
    question: How do I delete a path protection policy I no longer use?
  phrasing_ops: 5
  slug: akamai-url-protection-policies-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your URL protection settings for your security policies.
  name: Akamai URL protection policy actions API
  phrasing_intents:
  - id: get-url-protection-policies-actions
    intent: List URL protection policy actions
    question: What actions does each URL protection policy take when conditions are met?
  - id: put-url-protection-policy-action
    intent: Change a URL protection policy action
    question: How do I change what happens when a URL protection threshold is reached?
  phrasing_ops: 2
  slug: akamai-url-protection-policy-actions-api
- baseURL_template: https://{hostname}/edgeworkers/v1
  baseurl_source: spec_template
  description: The Validations API from Akamai — 1 operation(s) for validations.
  name: Akamai Validations API
  phrasing_intents:
  - id: post-validations
    intent: Validate an EdgeWorkers code bundle
    question: How do I check my EdgeWorkers code bundle for errors before deploying it?
  phrasing_ops: 1
  slug: akamai-validations-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your WAF attack groups.
  name: 'Akamai WAF rules: Attack groups API'
  phrasing_intents:
  - id: get-policy-attack-groups
    intent: List attack groups in a security policy
    question: Which attack groups are configured in my security policy?
  - id: get-policy-attack-group
    intent: Get the action of one attack group
    question: What action is set on a specific attack group?
  - id: put-attack-group
    intent: Change an attack group's action
    question: How do I block requests that trigger a particular attack group?
  - id: get-attack-group-condition-exception
    intent: List an attack group's exceptions
    question: Which requests are excluded from an attack group's inspection?
  - id: put-attack-group-condition-exception
    intent: Change an attack group's exceptions
    question: How do I stop an attack group from inspecting certain requests?
  phrasing_ops: 5
  slug: akamai-waf-rules-attack-groups-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the penalty box condition settings for your firewall rules.
  name: 'Akamai WAF rules: Evaluation Penalty box conditions API'
  phrasing_intents:
  - id: get-eval-policy-penalty-box-conditions
    intent: Get penalty box conditions in evaluation mode
    question: What penalty box conditions are set on a security policy in evaluation mode?
  - id: put-eval-policy-penalty-box-conditions
    intent: Set penalty box conditions in evaluation mode
    question: How do I change the penalty box conditions a security policy uses in evaluation mode?
  phrasing_ops: 2
  slug: akamai-waf-rules-evaluation-penalty-box-conditions-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your Web Application Firewall (WAF) rules and rule sets.
  name: 'Akamai WAF rules: General settings API'
  phrasing_intents:
  - id: get-policy-rules
    intent: List the actions of a policy's rules
    question: What action does each rule in my security policy take when triggered?
  - id: put-policy-rules
    intent: Upgrade a policy's KRS rule set
    question: How do I upgrade my security policy to the latest Kona rule set?
  - id: get-rules-upgrade-details
    intent: Preview changes in a KRS rule set upgrade
    question: What changed in the Kona rule set before I upgrade?
  - id: get-rule
    intent: Get the action of one rule
    question: What action does a specific rule take when triggered?
  - id: put-rule
    intent: Change what a rule does when triggered
    question: How do I change a rule from alerting to denying requests?
  - id: get-rule-condition-exception
    intent: List a rule's conditions and exceptions
    question: Which conditions and exceptions apply to a rule?
  - id: put-rule-condition-exception
    intent: Change a rule's conditions and exceptions
    question: How do I stop a rule from inspecting certain traffic?
  - id: get-rules-threat-intel
    intent: Check adaptive intelligence settings
    question: Is adaptive intelligence turned on for my security policy?
  phrasing_ops: 11
  slug: akamai-waf-rules-general-settings-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the penalty box settings for your Web Application Firewall implementation.
  name: 'Akamai WAF rules: Penalty box API'
  phrasing_intents:
  - id: get-policy-penalty-box
    intent: Get a security policy's penalty box settings
    question: Is the penalty box enabled on my security policy?
  - id: put-policy-penalty-box
    intent: Enable or change a policy's penalty box
    question: How do I block clients that trigger a WAF deny for ten minutes?
  phrasing_ops: 2
  slug: akamai-waf-rules-penalty-box-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the conditions used with your Web Application Firewall's penalty box.
  name: 'Akamai WAF rules: Penalty box conditions API'
  phrasing_intents:
  - id: get-policy-penalty-box-conditions
    intent: Get a security policy's penalty box conditions
    question: What conditions trigger the penalty box on my security policy?
  - id: put-policy-penalty-box-conditions
    intent: Set a security policy's penalty box conditions
    question: How do I change the penalty box conditions on a security policy?
  phrasing_ops: 2
  slug: akamai-waf-rules-penalty-box-conditions-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Quickly manage and mitigate risks resulting from the most recent high-profile, critical vulnerabilities. __Note__. Rapid rules are rules you can apply while we are still testing and perfecting them. O
  name: 'Akamai WAF rules: Rapid rules API'
  phrasing_intents:
  - id: get-policy-rapid-rules
    intent: List rapid rules
    question: Which rapid rules are in my security policy?
  - id: get-policy-rapid-rules-action
    intent: Get the default action for rapid rules
    question: What default action do rapid rules take?
  - id: put-policy-rapid-rules-action
    intent: Set the default action for rapid rules
    question: How do I make all rapid rules alert instead of deny?
  - id: get-policy-rapid-rules-status
    intent: Check whether rapid rules are enabled
    question: Are rapid rules turned on for my policy?
  - id: put-policy-rapid-rules-status
    intent: Enable or disable rapid rules
    question: How do I turn rapid rules on for a policy?
  - id: get-policy-rapid-rule-condition-exception
    intent: List a rapid rule's conditions and exceptions
    question: What conditions and exceptions apply to a rapid rule?
  - id: put-policy-rapid-rule-condition-exception
    intent: Update a rapid rule's conditions and exceptions
    question: How do I add exceptions to a rapid rule?
  - id: get-policy-rapid-rule-lock
    intent: Check a rapid rule's lock status
    question: Is a rapid rule locked so its action stays the same?
  phrasing_ops: 11
  slug: akamai-waf-rules-rapid-rules-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the tuning recommendations for your WAF attack groups.
  name: 'Akamai WAF rules: Tuning recommendations API'
  phrasing_intents:
  - id: post-recommendations
    intent: Accept, decline or reset a tuning recommendation
    question: How do I accept a tuning recommendation so it becomes an exception in my policy?
  - id: get-recommendations
    intent: List tuning recommendations for a policy
    question: What tuning recommendations does Adaptive Security Engine have for my security policy?
  - id: get-attack-group
    intent: List tuning recommendations for an attack group
    question: What tuning recommendations exist for one attack group?
  - id: get-recommendations-rule
    intent: List tuning recommendations for a rule
    question: What tuning recommendations does Adaptive Security Engine have for one rule?
  phrasing_ops: 4
  slug: akamai-waf-rules-tuning-recommendations-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the mode used with your WAF rules. Your mode you set determines how your rule sets are updated.
  name: 'Akamai WAF rules: Update mode API'
  phrasing_intents:
  - id: get-policy-mode
    intent: Get the WAF rule update mode
    question: Is my WAF rule set set to automatic or manual updates?
  - id: put-policy-mode
    intent: Change the WAF rule update mode
    question: How do I switch a WAF rule set from automatic to manual updates?
  phrasing_ops: 2
  slug: akamai-waf-rules-update-mode-api
- baseURL_template: https://{hostname}/cprg/v1
  baseurl_source: spec_template
  description: The Watermark limits API from Akamai — 2 operation(s) for watermark limits.
  name: Akamai Watermark limits API
  phrasing_intents:
  - id: get-cpcodes-watermark-limits
    intent: Get watermark limits for CP codes
    question: What watermark limit is set for my CP codes?
  - id: get-reporting-groups-watermark-limits
    intent: Get watermark limits for reporting groups
    question: What watermark limit is set for my reporting groups?
  phrasing_ops: 2
  slug: akamai-watermark-limits-api
- baseURL_template: https://{hostname}/adaptive-acceleration/v1
  baseurl_source: spec_template
  description: Get information about your Adaptive Acceleration report for an Ion property.
  name: Akamai Property report API
  phrasing_intents:
  - id: get-property
    intent: Get the Adaptive Acceleration report for a property
    question: Which Adaptive Acceleration rules apply to my Ion property?
  - id: post-property-reset
    intent: Reset the Adaptive Acceleration report
    question: How do I clear the Adaptive Acceleration report and rebuild it from real-user data?
  phrasing_ops: 2
  slug: akamai-property-report-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage your security configuration activations.
  name: Akamai Activations API
  phrasing_intents:
  - id: post-activations
    intent: Activate a security configuration globally
    question: How do I activate a Kona Site Defender or WAF configuration across all my hostnames?
  - id: post-activations
    intent: Activate an EdgeWorker version
    question: How do I push a new version of my EdgeWorker to production?
  - id: get-activations
    intent: List EdgeWorker activations
    question: Which versions of my EdgeWorker are currently active on staging?
  - id: post-rollback-to-previous-active-version
    intent: Roll back to the previous EdgeWorker version
    question: How do I undo a recent EdgeWorker activation and go back to the version that was active before?
  - id: get-activation
    intent: View one EdgeWorker activation
    question: How do I see the details of a single Site Defender activation?
  - id: delete-activation
    intent: Cancel a pending EdgeWorker activation
    question: How do I cancel an EdgeWorker activation that is still pending?
  - id: get-activation
    intent: Get activation details for a security configuration
    question: How far along is a security configuration activation, and what progress has it made?
  - id: post-network-list-activate
    intent: Activate a network list
    question: How do I activate the latest version of a network list to production?
  phrasing_ops: 10
  slug: akamai-activations-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: The Contracts and groups API from Akamai — 4 operation(s) for contracts and groups.
  name: Akamai Contracts and groups API
  phrasing_intents:
  - id: get-contracts-groups
    intent: List contracts and groups
    question: Which contracts and groups does my account have?
  - id: get-contracts-groups
    intent: List contracts and groups
    question: Which contract and group pairings can I use for the Application Security APIs?
  - id: get-contract-group-hosts
    intent: List hostnames for a contract and group
    question: Which hostnames can API consumers reach under a contract and group?
  - id: get-contract-group-hosts-acgs
    intent: List hostnames with access control groups
    question: Which hostnames are registered to an access control group?
  phrasing_ops: 4
  slug: akamai-contracts-and-groups-api
- baseURL_template: https://{hostname}/edgeworkers/v1
  baseurl_source: spec_template
  description: The Contracts API from Akamai — 1 operation(s) for contracts.
  name: Akamai Contracts API
  phrasing_intents:
  - id: get-contracts
    intent: List contract IDs for resource tiers
    question: Which contract IDs can I list resource tiers for?
  phrasing_ops: 1
  slug: akamai-contracts-api
- baseURL_template: https://{hostname}/cprg/v1
  baseurl_source: spec_template
  description: The CP codes API from Akamai — 2 operation(s) for cp codes.
  name: Akamai CP codes API
  phrasing_intents:
  - id: get-cpcodes
    intent: List CP codes
    question: Which CP codes are available in my account?
  - id: post-cpcodes
    intent: Create a CP code
    question: How do I create a new CP code for a product?
  - id: get-cpcode
    intent: Get a CP code
    question: What type and timezone does a CP code have?
  - id: put-cpcode
    intent: Update a CP code
    question: Can I change a CP code's name or timezone?
  phrasing_ops: 4
  slug: akamai-cp-codes-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: The Endpoints API from Akamai — 10 operation(s) for endpoints.
  name: Akamai Endpoints API
  phrasing_intents:
  - id: put-api-visibility
    intent: Hide or show an API in the discovered API list
    question: How do I hide an API from the discovered API list?
  - id: post-api-endpoint-resource
    intent: Create an API endpoint or add a resource
    question: How do I add a resource to an existing API endpoint?
  - id: get-discovered-api-endpoints
    intent: List discovered API endpoints for a hostname and base path
    question: Which API endpoints were discovered for a given hostname and base path?
  - id: post-endpoints
    intent: Register a new API endpoint
    question: How do I register a brand-new API endpoint?
  - id: get-endpoints
    intent: List API endpoints
    question: Which API endpoints are defined in my account?
  - id: post-endpoint-clone
    intent: Clone an existing API endpoint
    question: How do I clone an existing endpoint into a new one?
  - id: post-endpoints-file
    intent: Register an endpoint from an API definition file
    question: How do I import an API definition file to create an endpoint?
  - id: get-user-entitlements
    intent: List my permissions on API endpoints
    question: What permissions do I have on API endpoints?
  phrasing_ops: 12
  slug: akamai-endpoints-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The Graph QL API from Akamai — 1 operation(s) for graph ql.
  name: Akamai Graph QL API
  phrasing_intents:
  - id: get-graphql-settings
    intent: Get GraphQL caching settings for an endpoint version
    question: What GraphQL caching settings are configured for my endpoint version?
  - id: put-graphql-settings
    intent: Set GraphQL caching settings for an endpoint version
    question: How do I enable GraphQL caching on an endpoint version?
  phrasing_ops: 2
  slug: akamai-graph-ql-api
- baseURL_template: https://{hostname}/edgekv/v1
  baseurl_source: spec_template
  description: The Permission Groups API from Akamai — 4 operation(s) for permission groups.
  name: Akamai Permission Groups API
  phrasing_intents:
  - id: get-groups
    intent: List EdgeKV permission groups
    question: Which EdgeKV permission groups do I belong to and what can I do in each?
  - id: get-group
    intent: Get an EdgeKV permission group
    question: What permissions does a specific EdgeKV access group grant?
  - id: get-groups
    intent: List EdgeWorker permission groups
    question: Which EdgeWorker permission groups exist and what can I do in each?
  - id: get-group
    intent: Get an EdgeWorker permission group
    question: What permissions does a specific EdgeWorker group grant?
  phrasing_ops: 4
  slug: akamai-permission-groups-api
- baseURL_template: https://{hostname}/cprg/v1
  baseurl_source: spec_template
  description: The Products API from Akamai — 3 operation(s) for products.
  name: Akamai Products API
  phrasing_intents:
  - id: get-reporting-group-products
    intent: List products assigned to a reporting group
    question: Which products and services are assigned to a particular reporting group?
  - id: get-products
    intent: List products available under a contract
    question: What products and services can I create edge hostnames and CP codes for under my contract?
  - id: get-product-mapping-use-cases
    intent: List use cases for a product
    question: What use case scenarios does a product support for edge traffic?
  phrasing_ops: 3
  slug: akamai-products-api
- baseURL_template: https://{hostname}/edgeworkers/v1
  baseurl_source: spec_template
  description: The Properties API from Akamai — 6 operation(s) for properties.
  name: Akamai Properties API
  phrasing_intents:
  - id: get-properties
    intent: List properties that use an EdgeWorker
    question: Which properties are using a given EdgeWorker?
  - id: post-properties
    intent: Create or clone a property
    question: How do I create a new property from a rule tree?
  - id: get-properties
    intent: List properties for a contract and group
    question: What properties do I have access to in a contract and group?
  - id: get-property
    intent: Get a property
    question: What are the details of a specific property?
  - id: delete-property
    intent: Delete a property
    question: How do I remove a property that is no longer in use?
  - id: post-sandbox-properties
    intent: Add a property to a sandbox
    question: How do I add an existing property to a sandbox for testing?
  - id: get-sandbox-properties
    intent: List properties in a sandbox
    question: Which properties are available in my sandbox?
  - id: get-sandbox-property
    intent: Get a property in a sandbox
    question: What hostnames does a sandbox property serve?
  phrasing_ops: 12
  slug: akamai-properties-api
- baseURL_template: https://{hostname}/appsec/v1
  baseurl_source: spec_template
  description: Manage the email subscriptions for features within a specific security configuration.
  name: Akamai Subscriptions API
  phrasing_intents:
  - id: post-subscription-feature
    intent: Subscribe or unsubscribe emails to a config feature
    question: How do I get WAF rule update emails for a security configuration?
  - id: get-subscription-feature
    intent: List subscribers to a security config feature
    question: Who is subscribed to the AAG tuning recommendations for a security configuration?
  - id: post-notifications-subscribe
    intent: Subscribe recipients to network list changes
    question: How do I get notified when network lists change?
  - id: post-notifications-unsubscribe
    intent: Unsubscribe recipients from network list changes
    question: How do I stop recipients from getting network list change emails?
  phrasing_ops: 4
  slug: akamai-subscriptions-api
- baseURL_template: https://{hostname}/edgeworkers/v1
  baseurl_source: spec_template
  description: The Versions API from Akamai — 11 operation(s) for versions.
  name: Akamai Versions API
  phrasing_intents:
  - id: post-versions
    intent: Create a new EdgeWorker version
    question: How do I deploy a new version of an EdgeWorker?
  - id: get-versions
    intent: List an EdgeWorker's versions
    question: What versions of an EdgeWorker have I deployed?
  - id: get-version
    intent: Get an EdgeWorker version's details
    question: What does a specific EdgeWorker version contain?
  - id: delete-version
    intent: Delete an EdgeWorker version
    question: Can I remove an old EdgeWorker version?
  - id: get-version-content
    intent: Download an EdgeWorker's code bundle
    question: Where do I download the code my EdgeWorker runs?
  - id: get-endpoint-versions
    intent: List an API endpoint's versions
    question: Which versions exist for my API endpoint?
  - id: get-endpoint-version
    intent: Get an API endpoint version's summary
    question: What does a specific endpoint version summary include?
  - id: put-endpoint-version
    intent: Edit an API endpoint version
    question: How do I change the hosts or security settings of an endpoint version?
  phrasing_ops: 15
  slug: akamai-versions-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The Filter operations API from Akamai, part of the API Definitions v2 API, for filter operations.
  name: Akamai Filter operations API
  phrasing_intents:
  - id: post-search-operation
    intent: Query operations by hostnames and paths
    question: How do I find operations hosted on specific API endpoints?
  - id: get-search-operations
    intent: Search operations by query type
    question: Which API operations are active in production right now?
  phrasing_ops: 2
  slug: akamai-filter-operations-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The Multistep groups API from Akamai, part of the API Definitions v2 API, for multistep groups.
  name: Akamai Multistep groups API
  phrasing_intents:
  - id: post-multistep-group-details
    intent: Create a multistep group
    question: How do I group several operations into a multistep flow?
  - id: get-multistep-group-details
    intent: List multistep groups on an endpoint version
    question: Which multistep groups are defined on my endpoint version?
  - id: get-multistep-groups
    intent: Get a multistep group
    question: What is the name of a specific multistep group?
  - id: put-multistep-groups
    intent: Rename a multistep group
    question: Can I rename an existing multistep group?
  - id: delete-multistep-groups
    intent: Delete a multistep group and its operations
    question: How do I remove a multistep group?
  phrasing_ops: 5
  slug: akamai-multistep-groups-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The Resource operations API from Akamai, part of the API Definitions v2 API, for resource operations.
  name: Akamai Resource operations API
  phrasing_intents:
  - id: post-resource-operation
    intent: Create an operation on an API resource
    question: How do I define a new operation on a resource to protect it from bots?
  - id: get-resource-operations
    intent: List the operations on an API resource
    question: What operations are defined on a resource of my endpoint?
  - id: get-resource-operation
    intent: Get one operation on an API resource
    question: What method and purpose does a specific resource operation have?
  - id: put-resource-operation
    intent: Update an operation on an API resource
    question: Can I change the method or purpose of an existing resource operation?
  - id: delete-resource-operation
    intent: Delete an operation from an API resource
    question: How do I remove an operation from a resource?
  phrasing_ops: 5
  slug: akamai-resource-operations-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The Resources and operations API from Akamai, part of the API Definitions v2 API, for resources and operations.
  name: Akamai Resources and operations API
  phrasing_intents:
  - id: get-resources-and-operations
    intent: List resources and operations of an endpoint version
    question: What resources and operations does my API endpoint version expose?
  phrasing_ops: 1
  slug: akamai-resources-and-operations-api
- baseURL_template: https://{hostname}/api-definitions/v2
  baseurl_source: spec_template
  description: The Verify operations API from Akamai, part of the API Definitions v2 API, for verify operations.
  name: Akamai Verify operations API
  phrasing_intents:
  - id: post-operation
    intent: Verify that API operations exist
    question: How do I check whether the operations I listed actually exist in the API?
  phrasing_ops: 1
  slug: akamai-verify-operations-api
- description: Akamai provides a comprehensive set of REST APIs for managing and configuring their platform services, including API security, CDN, edge computing, and security products. The APIs use the Akamai EdgeG
  name: Akamai APIs
  slug: akamai-apis
artifact_total: 1014
asyncapis:
- description: ''
  name: Akamai Event Surface
  slug: akamai-event-surface
collections:
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens API'
  slug: open-akamai-access-tokens-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Activation history API'
  slug: open-akamai-activation-history-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Activation status API'
  slug: open-akamai-activation-status-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Activations API'
  slug: open-akamai-activations-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Active property hostnames API'
  slug: open-akamai-active-property-hostnames-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition API'
  slug: open-akamai-api-definitions
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens API endpoints API'
  slug: open-akamai-api-endpoints-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens API privacy API'
  slug: open-akamai-api-privacy-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens API request constraints API'
  slug: open-akamai-api-request-constraints-api
- collection_type: open
  name: 'Akamai: Application Security API'
  slug: open-akamai-application-security
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Attack payload logs API'
  slug: open-akamai-attack-payload-logs-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Available hostnames API'
  slug: open-akamai-available-hostnames-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Behavioral DDoS profile actions API'
  slug: open-akamai-behavioral-ddos-profile-actions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Behavioral DDoS profiles API'
  slug: open-akamai-behavioral-ddos-profiles-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Behavioral DDoS protection profiles API'
  slug: open-akamai-behavioral-ddos-protection-profiles-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Build API'
  slug: open-akamai-build-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Bulk activations API'
  slug: open-akamai-bulk-activations-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Bulk patch API'
  slug: open-akamai-bulk-patch-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Bulk search API'
  slug: open-akamai-bulk-search-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Bulk versioning API'
  slug: open-akamai-bulk-versioning-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Bypass network lists API'
  slug: open-akamai-bypass-network-lists-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Cache API'
  slug: open-akamai-cache-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Cache tag API'
  slug: open-akamai-cache-tag-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Categories API'
  slug: open-akamai-categories-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Challenge actions API'
  slug: open-akamai-challenge-actions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Changes API'
  slug: open-akamai-changes-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Client reputation API'
  slug: open-akamai-client-reputation-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Client settings API'
  slug: open-akamai-client-settings-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Client-Side Protections & Compliance API'
  slug: open-akamai-client-side-protections-compliance-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Configuration: Evaluation hostnames API'
  slug: open-akamai-configuration-evaluation-hostnames-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Configuration version diff API'
  slug: open-akamai-configuration-version-diff-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Configuration version export API'
  slug: open-akamai-configuration-version-export-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Contracts and groups API'
  slug: open-akamai-contracts-and-groups-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Contracts API'
  slug: open-akamai-contracts-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Cookie Settings API'
  slug: open-akamai-cookie-settings-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens CORS API'
  slug: open-akamai-cors-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens CP code API'
  slug: open-akamai-cp-code-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens CP codes API'
  slug: open-akamai-cp-codes-api
- collection_type: open
  name: 'Akamai: CP Codes and Reporting Groups API'
  slug: open-akamai-cp-codes
- collection_type: open
  name: 'Akamai: Certificate Provisioning System API'
  slug: open-akamai-cps
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Custom behaviors API'
  slug: open-akamai-custom-behaviors-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Custom overrides API'
  slug: open-akamai-custom-overrides-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Custom rule actions API'
  slug: open-akamai-custom-rule-actions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens CVE Protections lookup API'
  slug: open-akamai-cve-protections-lookup-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Deactivations API'
  slug: open-akamai-deactivations-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Deployments API'
  slug: open-akamai-deployments-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Discovered APIs API'
  slug: open-akamai-discovered-apis-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Edge hostnames API'
  slug: open-akamai-edge-hostnames-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens EdgeKV status API'
  slug: open-akamai-edgekv-status-api
- collection_type: open
  name: 'Akamai: EdgeKV API'
  slug: open-akamai-edgekv
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens EdgeWorker IDs API'
  slug: open-akamai-edgeworker-ids-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens EdgeWorkers API'
  slug: open-akamai-edgeworkers-api
- collection_type: open
  name: 'Akamai: EdgeWorkers API'
  slug: open-akamai-edgeworkers
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Elements API'
  slug: open-akamai-elements-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Endpoints API'
  slug: open-akamai-endpoints-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Enrollments API'
  slug: open-akamai-enrollments-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Error responses API'
  slug: open-akamai-error-responses-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Evasive path match API'
  slug: open-akamai-evasive-path-match-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Events API'
  slug: open-akamai-events-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Failover hostnames API'
  slug: open-akamai-failover-hostnames-api
- collection_type: open
  name: 'Akamai: Fast Purge API'
  slug: open-akamai-fast-purge
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens General configuration settings API'
  slug: open-akamai-general-configuration-settings-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens General policy settings API'
  slug: open-akamai-general-policy-settings-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens GraphQL API'
  slug: open-akamai-graphql-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Groups API'
  slug: open-akamai-groups-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens GZIP API'
  slug: open-akamai-gzip-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Hostname buckets API'
  slug: open-akamai-hostname-buckets-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Hostname coverage API'
  slug: open-akamai-hostname-coverage-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Hostnames API'
  slug: open-akamai-hostnames-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens HTTP header logs API'
  slug: open-akamai-http-header-logs-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Include activations API'
  slug: open-akamai-include-activations-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Include version rules API'
  slug: open-akamai-include-version-rules-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Include versions API'
  slug: open-akamai-include-versions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Includes API'
  slug: open-akamai-includes-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens IP/Geo Firewall settings API'
  slug: open-akamai-ip-geo-firewall-settings-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Items API'
  slug: open-akamai-items-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens JA4 Client TLS Fingerprint API'
  slug: open-akamai-ja4-client-tls-fingerprint-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens JWT API'
  slug: open-akamai-jwt-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Limits API'
  slug: open-akamai-limits-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Malware policy actions API'
  slug: open-akamai-malware-policy-actions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Maps API'
  slug: open-akamai-maps-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Match targets API'
  slug: open-akamai-match-targets-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Namespaces API'
  slug: open-akamai-namespaces-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Network lists API'
  slug: open-akamai-network-lists-api
- collection_type: open
  name: 'Akamai: Network Lists API'
  slug: open-akamai-network-lists
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Onboarding: Activations and status API'
  slug: open-akamai-onboarding-activations-and-status-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Onboarding: Creation and settings API'
  slug: open-akamai-onboarding-creation-and-settings-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Onboarding: Post-activation validation API'
  slug: open-akamai-onboarding-post-activation-validation-api
- collection_type: open
  name: 'Akamai: Property Manager API'
  slug: open-akamai-papi
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Permission groups API'
  slug: open-akamai-permission-groups-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Personally identifiable information API'
  slug: open-akamai-personally-identifiable-information-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens PII learning API'
  slug: open-akamai-pii-learning-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Pragma settings API'
  slug: open-akamai-pragma-settings-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Prefetch requests API'
  slug: open-akamai-prefetch-requests-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Products API'
  slug: open-akamai-products-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Properties API'
  slug: open-akamai-properties-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Property activations API'
  slug: open-akamai-property-activations-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Property hostnames API'
  slug: open-akamai-property-hostnames-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Property version hostnames API'
  slug: open-akamai-property-version-hostnames-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Property version includes API'
  slug: open-akamai-property-version-includes-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Property version rules API'
  slug: open-akamai-property-version-rules-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Property versions API'
  slug: open-akamai-property-versions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Protections API'
  slug: open-akamai-protections-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Rate limits API'
  slug: open-akamai-rate-limits-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Rate policy actions API'
  slug: open-akamai-rate-policy-actions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Reporting groups API'
  slug: open-akamai-reporting-groups-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Reports API'
  slug: open-akamai-reports-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Reputation analysis API'
  slug: open-akamai-reputation-analysis-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Request body inspection limits API'
  slug: open-akamai-request-body-inspection-limits-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Request body size API'
  slug: open-akamai-request-body-size-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Resource tiers API'
  slug: open-akamai-resource-tiers-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Resources API'
  slug: open-akamai-resources-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Revisions API'
  slug: open-akamai-revisions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Rotate JWT API'
  slug: open-akamai-rotate-jwt-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Routing API'
  slug: open-akamai-routing-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Rule formats API'
  slug: open-akamai-rule-formats-api
- collection_type: open
  name: 'Akamai: Sandbox API'
  slug: open-akamai-sandbox
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Sandboxes API'
  slug: open-akamai-sandboxes-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Schemas API'
  slug: open-akamai-schemas-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Search API'
  slug: open-akamai-search-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Secure tokens API'
  slug: open-akamai-secure-tokens-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Security policy: Conditions and exceptions API'
  slug: open-akamai-security-policy-conditions-and-exceptions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Security policy: Evaluation attack groups API'
  slug: open-akamai-security-policy-evaluation-attack-groups-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Security policy: Evaluation hostnames API'
  slug: open-akamai-security-policy-evaluation-hostnames-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Security policy: Evaluation mode API'
  slug: open-akamai-security-policy-evaluation-mode-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Security policy: Evaluation penalty box API'
  slug: open-akamai-security-policy-evaluation-penalty-box-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Security policy: Evaluation rules API'
  slug: open-akamai-security-policy-evaluation-rules-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Shared resources: Custom deny actions API'
  slug: open-akamai-shared-resources-custom-deny-actions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Shared resources: Custom rules API'
  slug: open-akamai-shared-resources-custom-rules-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Shared resources: Malware policies API'
  slug: open-akamai-shared-resources-malware-policies-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Shared resources: Rate policies API'
  slug: open-akamai-shared-resources-rate-policies-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Shared resources: Reputation profiles API'
  slug: open-akamai-shared-resources-reputation-profiles-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens SIEM settings API'
  slug: open-akamai-siem-settings-api
- collection_type: open
  name: 'Akamai: SIEM Integration API'
  slug: open-akamai-siem
- collection_type: open
  name: 'Akamai: Site Shield API'
  slug: open-akamai-site-shield
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Slow POST protections API'
  slug: open-akamai-slow-post-protections-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Subscriptions API'
  slug: open-akamai-subscriptions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens URL/ARL API'
  slug: open-akamai-url-arl-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens URL protection policies API'
  slug: open-akamai-url-protection-policies-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens URL protection policy actions API'
  slug: open-akamai-url-protection-policy-actions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Validations API'
  slug: open-akamai-validations-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Versions API'
  slug: open-akamai-versions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens WAF rules: Attack groups API'
  slug: open-akamai-waf-rules-attack-groups-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens WAF rules: Evaluation Penalty box conditions API'
  slug: open-akamai-waf-rules-evaluation-penalty-box-conditions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens WAF rules: General settings API'
  slug: open-akamai-waf-rules-general-settings-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens WAF rules: Penalty box API'
  slug: open-akamai-waf-rules-penalty-box-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens WAF rules: Penalty box conditions API'
  slug: open-akamai-waf-rules-penalty-box-conditions-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens WAF rules: Rapid rules API'
  slug: open-akamai-waf-rules-rapid-rules-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens WAF rules: Tuning recommendations API'
  slug: open-akamai-waf-rules-tuning-recommendations-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens WAF rules: Update mode API'
  slug: open-akamai-waf-rules-update-mode-api
- collection_type: open
  name: 'Akamai: API Endpoint Definition Access tokens Watermark limits API'
  slug: open-akamai-watermark-limits-api
common:
- group: design
  href: https://artifacts.apis.io/akamai/json-ld/akamai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/akamai-context.jsonld
- group: design
  href: https://artifacts.apis.io/akamai/rules/akamai-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/akamai-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/akamai/rules/akamai-rules.yml
  title: ''
  type: Spectral
  url: rules/akamai-rules.yml
- group: design
  href: https://artifacts.apis.io/akamai/rules/akamai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/akamai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/akamai/vocabulary/akamai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/akamai-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/akamai/hosts/akamai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/akamai-hosts.yml
- group: build
  href: https://artifacts.apis.io/akamai/integrations/akamai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/akamai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/akamai/vendors/akamai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/akamai-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/akamai/plans/akamai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akamai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/akamai/rate-limits/akamai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/akamai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/akamai/finops/akamai-finops.yml
  title: ''
  type: FinOps
  url: finops/akamai-finops.yml
- group: other
  href: https://artifacts.apis.io/akamai/vendor-facets/akamai-vendor-facets.yml
  title: ''
  type: VendorFacets
  url: vendor-facets/akamai-vendor-facets.yml
- group: auth
  href: https://artifacts.apis.io/akamai/scopes/akamai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/akamai-scopes.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://techdocs.akamai.com
- group: docs
  title: ''
  type: APIReference
  url: https://techdocs.akamai.com/home/page/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://techdocs.akamai.com/developer/docs/make-your-first-api-call
- group: start
  title: ''
  type: SignUp
  url: https://login.linode.com/signup
- group: start
  title: ''
  type: Login
  url: https://control.akamai.com
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/akamai/akamai-apis
- group: agent
  href: https://artifacts.apis.io/akamai/well-known/akamai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/akamai-well-known.yml
- group: other
  href: https://artifacts.apis.io/akamai/well-known/akamai-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/akamai-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/akamai/mcp/akamai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/akamai-mcp.yml
- group: build
  href: https://artifacts.apis.io/akamai/mcp/akamai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/akamai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/akamai/llms/akamai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/akamai-llms.txt
- group: other
  href: https://artifacts.apis.io/akamai/overlays/akamai-ccu-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/akamai-ccu-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/akamai/overlays/akamai-papi-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/akamai-papi-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/akamai/overlays/akamai-edgeworkers-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/akamai-edgeworkers-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/akamai/overlays/akamai-config-dns-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/akamai-config-dns-v2-overlay.yaml
- group: design
  href: https://artifacts.apis.io/akamai/conformance/akamai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/akamai-conformance.yml
- group: design
  href: https://artifacts.apis.io/akamai/errors/akamai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/akamai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/akamai/lifecycle/akamai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/akamai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/akamai/lifecycle/akamai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/akamai-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/akamai/sandbox/akamai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/akamai-sandbox.yml
- group: design
  href: https://artifacts.apis.io/akamai/conventions/akamai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/akamai-conventions.yml
- group: build
  href: https://artifacts.apis.io/akamai/cli/akamai-cli.yml
  title: ''
  type: CLI
  url: cli/akamai-cli.yml
- group: design
  href: https://artifacts.apis.io/akamai/data-model/akamai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/akamai-data-model.yml
- group: design
  href: https://artifacts.apis.io/akamai/asyncapi/akamai-event-surface.yml
  title: ''
  type: Webhooks
  url: asyncapi/akamai-event-surface.yml
- group: agent
  href: https://artifacts.apis.io/akamai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/akamai/capabilities/akamai-capability-edges.yml
  title: Akamai Business Capability Map
  type: CapabilityMap
  url: capabilities/akamai-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/akamai/akamai-apis/issues
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/akamai/akamai-apis/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/akamai/agentic-access/akamai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/akamai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/akamai/security/akamai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akamai-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/akamai-technologies
- group: company
  title: ''
  type: Website
  url: https://www.akamai.com/
- group: start
  title: ''
  type: Portal
  url: https://techdocs.akamai.com/home/page/apis
- group: docs
  title: ''
  type: Documentation
  url: https://techdocs.akamai.com/
- group: auth
  title: ''
  type: Authentication
  url: https://techdocs.akamai.com/developer/docs/set-up-authentication-credentials
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/akamai
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/akamai/akamai-apis
- group: company
  title: ''
  type: Blog
  url: https://www.akamai.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.akamai.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://www.akamaistatus.com/
- group: company
  title: ''
  type: Website
  url: https://www.akamai.com/products/api-security
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/akamai/edge-skills
coverage:
  checked: '2026-12-06'
  detail: Access to OpenAPI spec at developers.akamai.com/openapi.json returns HTTP 403, indicating authentication is required.
  evidence:
  - status: 403
    url: https://developers.akamai.com/openapi.json
  reason: auth-required
  state: gated
created: '2025-01-08'
description: Akamai is a global content delivery network (CDN), cloud services, and cybersecurity company that helps organizations deliver fast, reliable, and secure digital experiences. Akamai's intelligent edge platform spans over 4,000 locations in 130+ countries, enabling customers to accelerate content delivery, protect against cyberattacks, and run cloud applications at the edge of the internet.
examples:
- key_count: 6
  name: Akamai Delete Activation Example
  slug: akamai-delete-activation-example
- key_count: 6
  name: Akamai Delete Behavioral Ddos Profile Example
  slug: akamai-delete-behavioral-ddos-profile-example
- key_count: 6
  name: Akamai Delete Category Example
  slug: akamai-delete-category-example
- key_count: 6
  name: Akamai Delete Challenge Action Example
  slug: akamai-delete-challenge-action-example
- key_count: 6
  name: Akamai Delete Config Custom Rule Example
  slug: akamai-delete-config-custom-rule-example
- key_count: 6
  name: Akamai Delete Config Example
  slug: akamai-delete-config-example
- key_count: 6
  name: Akamai Delete Custom Deny Example
  slug: akamai-delete-custom-deny-example
- key_count: 6
  name: Akamai Delete Enrollment Change Example
  slug: akamai-delete-enrollment-change-example
- key_count: 6
  name: Akamai Delete Enrollment Example
  slug: akamai-delete-enrollment-example
- key_count: 6
  name: Akamai Delete Include Activation Example
  slug: akamai-delete-include-activation-example
- key_count: 6
  name: Akamai Delete Include Example
  slug: akamai-delete-include-example
- key_count: 6
  name: Akamai Delete Item Example
  slug: akamai-delete-item-example
- key_count: 6
  name: Akamai Delete Malware Policy Example
  slug: akamai-delete-malware-policy-example
- key_count: 6
  name: Akamai Delete Match Target Example
  slug: akamai-delete-match-target-example
- key_count: 6
  name: Akamai Delete Network List Elements Example
  slug: akamai-delete-network-list-elements-example
- key_count: 6
  name: Akamai Delete Network List Example
  slug: akamai-delete-network-list-example
- key_count: 6
  name: Akamai Delete Onboarding Example
  slug: akamai-delete-onboarding-example
- key_count: 6
  name: Akamai Delete Policy Example
  slug: akamai-delete-policy-example
- key_count: 6
  name: Akamai Delete Property Activation Example
  slug: akamai-delete-property-activation-example
- key_count: 6
  name: Akamai Delete Property Example
  slug: akamai-delete-property-example
- key_count: 6
  name: Akamai Delete Property Hostname Activations Example
  slug: akamai-delete-property-hostname-activations-example
- key_count: 6
  name: Akamai Delete Rate Policy Example
  slug: akamai-delete-rate-policy-example
- key_count: 6
  name: Akamai Delete Reporting Group Example
  slug: akamai-delete-reporting-group-example
- key_count: 6
  name: Akamai Delete Reputation Profile Example
  slug: akamai-delete-reputation-profile-example
- key_count: 6
  name: Akamai Delete Token Example
  slug: akamai-delete-token-example
- key_count: 6
  name: Akamai Delete Url Protection Policy Example
  slug: akamai-delete-url-protection-policy-example
- key_count: 6
  name: Akamai Delete Version Number Example
  slug: akamai-delete-version-number-example
- key_count: 6
  name: Akamai Get Activation Example
  slug: akamai-get-activation-example
- key_count: 6
  name: Akamai Get Activation History Example
  slug: akamai-get-activation-history-example
- key_count: 6
  name: Akamai Get Activations Example
  slug: akamai-get-activations-example
- key_count: 6
  name: Akamai Get Activations Status Example
  slug: akamai-get-activations-status-example
- key_count: 6
  name: Akamai Get Advanced Settings Attack Payload Logging Example
  slug: akamai-get-advanced-settings-attack-payload-logging-example
- key_count: 6
  name: Akamai Get Advanced Settings Cookie Settings Example
  slug: akamai-get-advanced-settings-cookie-settings-example
- key_count: 6
  name: Akamai Get Advanced Settings Logging Example
  slug: akamai-get-advanced-settings-logging-example
- key_count: 6
  name: Akamai Get Advanced Settings Pii Learning Example
  slug: akamai-get-advanced-settings-pii-learning-example
- key_count: 6
  name: Akamai Get Advanced Settings Pragma Header Example
  slug: akamai-get-advanced-settings-pragma-header-example
- key_count: 6
  name: Akamai Get Advanced Settings Prefetch Example
  slug: akamai-get-advanced-settings-prefetch-example
- key_count: 6
  name: Akamai Get Advanced Settings Request Body Example
  slug: akamai-get-advanced-settings-request-body-example
- key_count: 6
  name: Akamai Get Api Details Example
  slug: akamai-get-api-details-example
- key_count: 6
  name: Akamai Get Api Endpoints Example
  slug: akamai-get-api-endpoints-example
- key_count: 6
  name: Akamai Get Api List Example
  slug: akamai-get-api-list-example
- key_count: 6
  name: Akamai Get Api Privacy Settings Example
  slug: akamai-get-api-privacy-settings-example
- key_count: 6
  name: Akamai Get Api Request Constraints Example
  slug: akamai-get-api-request-constraints-example
- key_count: 6
  name: Akamai Get Attack Group Condition Exception Example
  slug: akamai-get-attack-group-condition-exception-example
- key_count: 6
  name: Akamai Get Attack Group Example
  slug: akamai-get-attack-group-example
- key_count: 6
  name: Akamai Get Available Behaviors Example
  slug: akamai-get-available-behaviors-example
- key_count: 6
  name: Akamai Get Available Criteria Example
  slug: akamai-get-available-criteria-example
- key_count: 6
  name: Akamai Get Behavioral Ddos Actions Example
  slug: akamai-get-behavioral-ddos-actions-example
- key_count: 6
  name: Akamai Get Behavioral Ddos Profile Example
  slug: akamai-get-behavioral-ddos-profile-example
- key_count: 6
  name: Akamai Get Behavioral Ddos Profiles Example
  slug: akamai-get-behavioral-ddos-profiles-example
- key_count: 6
  name: Akamai Get Build Example
  slug: akamai-get-build-example
- key_count: 6
  name: Akamai Get Bulk Activation Example
  slug: akamai-get-bulk-activation-example
- key_count: 6
  name: Akamai Get Bulk Patch Example
  slug: akamai-get-bulk-patch-example
- key_count: 6
  name: Akamai Get Bulk Search Example
  slug: akamai-get-bulk-search-example
- key_count: 6
  name: Akamai Get Bulk Version Example
  slug: akamai-get-bulk-version-example
- key_count: 6
  name: Akamai Get Bypass Network Lists Example
  slug: akamai-get-bypass-network-lists-example
- key_count: 6
  name: Akamai Get Bypass Network Lists Per Policy Example
  slug: akamai-get-bypass-network-lists-per-policy-example
- key_count: 6
  name: Akamai Get Cache Settings Example
  slug: akamai-get-cache-settings-example
- key_count: 6
  name: Akamai Get Categories Example
  slug: akamai-get-categories-example
- key_count: 6
  name: Akamai Get Category Example
  slug: akamai-get-category-example
- key_count: 6
  name: Akamai Get Challenge Action Example
  slug: akamai-get-challenge-action-example
- key_count: 6
  name: Akamai Get Challenge Actions Example
  slug: akamai-get-challenge-actions-example
- key_count: 6
  name: Akamai Get Change Allowed Input Param Example
  slug: akamai-get-change-allowed-input-param-example
- key_count: 6
  name: Akamai Get Change Deployment Schedule Example
  slug: akamai-get-change-deployment-schedule-example
- key_count: 6
  name: Akamai Get Client Settings Example
  slug: akamai-get-client-settings-example
- key_count: 6
  name: Akamai Get Condition Exception Example
  slug: akamai-get-condition-exception-example
- key_count: 6
  name: Akamai Get Config Custom Rule Example
  slug: akamai-get-config-custom-rule-example
- key_count: 6
  name: Akamai Get Config Example
  slug: akamai-get-config-example
- key_count: 6
  name: Akamai Get Config Versions Example
  slug: akamai-get-config-versions-example
- key_count: 6
  name: Akamai Get Configs Custom Rules Example
  slug: akamai-get-configs-custom-rules-example
- key_count: 6
  name: Akamai Get Configs Example
  slug: akamai-get-configs-example
- key_count: 6
  name: Akamai Get Contract Group Hosts Acgs Example
  slug: akamai-get-contract-group-hosts-acgs-example
- key_count: 6
  name: Akamai Get Contract Group Hosts Example
  slug: akamai-get-contract-group-hosts-example
- key_count: 6
  name: Akamai Get Contracts Example
  slug: akamai-get-contracts-example
- key_count: 6
  name: Akamai Get Contracts Groups Example
  slug: akamai-get-contracts-groups-example
- key_count: 6
  name: Akamai Get Cors Settings Example
  slug: akamai-get-cors-settings-example
- key_count: 6
  name: Akamai Get Coverage Match Targets Example
  slug: akamai-get-coverage-match-targets-example
- key_count: 6
  name: Akamai Get Cpcode Example
  slug: akamai-get-cpcode-example
- key_count: 6
  name: Akamai Get Cpcodes Example
  slug: akamai-get-cpcodes-example
- key_count: 6
  name: Akamai Get Cpcodes Watermark Limits Example
  slug: akamai-get-cpcodes-watermark-limits-example
- key_count: 6
  name: Akamai Get Custom Behavior Example
  slug: akamai-get-custom-behavior-example
- key_count: 6
  name: Akamai Get Custom Behaviors Example
  slug: akamai-get-custom-behaviors-example
- key_count: 6
  name: Akamai Get Custom Deny Action Example
  slug: akamai-get-custom-deny-action-example
- key_count: 6
  name: Akamai Get Custom Deny Actions Example
  slug: akamai-get-custom-deny-actions-example
- key_count: 6
  name: Akamai Get Custom Override Example
  slug: akamai-get-custom-override-example
- key_count: 6
  name: Akamai Get Custom Overrides Example
  slug: akamai-get-custom-overrides-example
- key_count: 6
  name: Akamai Get Custom Rules Example
  slug: akamai-get-custom-rules-example
- key_count: 6
  name: Akamai Get Cve Example
  slug: akamai-get-cve-example
- key_count: 6
  name: Akamai Get Cves Example
  slug: akamai-get-cves-example
- key_count: 6
  name: Akamai Get Deactivation Example
  slug: akamai-get-deactivation-example
- key_count: 6
  name: Akamai Get Deactivations Example
  slug: akamai-get-deactivations-example
- key_count: 6
  name: Akamai Get Deployment Staging Example
  slug: akamai-get-deployment-staging-example
- key_count: 6
  name: Akamai Get Deployments Example
  slug: akamai-get-deployments-example
- key_count: 6
  name: Akamai Get Deployments Production Example
  slug: akamai-get-deployments-production-example
- key_count: 6
  name: Akamai Get Discovered Api Endpoints Example
  slug: akamai-get-discovered-api-endpoints-example
- key_count: 6
  name: Akamai Get Dv History Example
  slug: akamai-get-dv-history-example
- key_count: 6
  name: Akamai Get Edgehostname Example
  slug: akamai-get-edgehostname-example
- key_count: 6
  name: Akamai Get Edgehostnames Example
  slug: akamai-get-edgehostnames-example
- key_count: 6
  name: Akamai Get Endpoint Version Example
  slug: akamai-get-endpoint-version-example
- key_count: 6
  name: Akamai Get Endpoint Version Pii Settings Example
  slug: akamai-get-endpoint-version-pii-settings-example
- key_count: 6
  name: Akamai Get Endpoint Version Piis Example
  slug: akamai-get-endpoint-version-piis-example
- key_count: 6
  name: Akamai Get Endpoint Version Resource Example
  slug: akamai-get-endpoint-version-resource-example
- key_count: 6
  name: Akamai Get Endpoint Version Resources Example
  slug: akamai-get-endpoint-version-resources-example
- key_count: 6
  name: Akamai Get Endpoint Versions Example
  slug: akamai-get-endpoint-versions-example
- key_count: 6
  name: Akamai Get Endpoints Example
  slug: akamai-get-endpoints-example
- key_count: 6
  name: Akamai Get Enrollment Change Example
  slug: akamai-get-enrollment-change-example
- key_count: 6
  name: Akamai Get Enrollment Example
  slug: akamai-get-enrollment-example
- key_count: 6
  name: Akamai Get Enrollments Example
  slug: akamai-get-enrollments-example
- key_count: 6
  name: Akamai Get Error Response Setting Example
  slug: akamai-get-error-response-setting-example
- key_count: 6
  name: Akamai Get Error Responses Type Example
  slug: akamai-get-error-responses-type-example
- key_count: 6
  name: Akamai Get Eval Group Condition Exception Example
  slug: akamai-get-eval-group-condition-exception-example
- key_count: 6
  name: Akamai Get Eval Hostnames Example
  slug: akamai-get-eval-hostnames-example
- key_count: 6
  name: Akamai Get Eval Policy Penalty Box Conditions Example
  slug: akamai-get-eval-policy-penalty-box-conditions-example
- key_count: 6
  name: Akamai Get Eval Policy Penalty Box Example
  slug: akamai-get-eval-policy-penalty-box-example
- key_count: 6
  name: Akamai Get Evasive Path Match Example
  slug: akamai-get-evasive-path-match-example
- key_count: 6
  name: Akamai Get Evasive Path Match Per Config Example
  slug: akamai-get-evasive-path-match-per-config-example
- key_count: 6
  name: Akamai Get Export Config Version Async Result Example
  slug: akamai-get-export-config-version-async-result-example
- key_count: 6
  name: Akamai Get Export Config Version Async Task Status Example
  slug: akamai-get-export-config-version-async-task-status-example
- key_count: 6
  name: Akamai Get Export Config Version Example
  slug: akamai-get-export-config-version-example
- key_count: 6
  name: Akamai Get Failover Hostnames Example
  slug: akamai-get-failover-hostnames-example
- key_count: 6
  name: Akamai Get Graphql Settings Example
  slug: akamai-get-graphql-settings-example
- key_count: 6
  name: Akamai Get Group Example
  slug: akamai-get-group-example
- key_count: 6
  name: Akamai Get Group Items Example
  slug: akamai-get-group-items-example
- key_count: 6
  name: Akamai Get Groups Example
  slug: akamai-get-groups-example
- key_count: 6
  name: Akamai Get Gzip Settings Example
  slug: akamai-get-gzip-settings-example
- key_count: 6
  name: Akamai Get History Certificates Example
  slug: akamai-get-history-certificates-example
- key_count: 6
  name: Akamai Get History Changes Example
  slug: akamai-get-history-changes-example
- key_count: 6
  name: Akamai Get Hostname Audit History Example
  slug: akamai-get-hostname-audit-history-example
- key_count: 6
  name: Akamai Get Hostname Coverage Example
  slug: akamai-get-hostname-coverage-example
- key_count: 6
  name: Akamai Get Hostname Coverage Overlapping Example
  slug: akamai-get-hostname-coverage-overlapping-example
- key_count: 6
  name: Akamai Get Hostnames Example
  slug: akamai-get-hostnames-example
- key_count: 6
  name: Akamai Get Id Example
  slug: akamai-get-id-example
- key_count: 6
  name: Akamai Get Id Resource Tier Example
  slug: akamai-get-id-resource-tier-example
- key_count: 6
  name: Akamai Get Ids Example
  slug: akamai-get-ids-example
- key_count: 6
  name: Akamai Get Include Activation Example
  slug: akamai-get-include-activation-example
- key_count: 6
  name: Akamai Get Include Activations Example
  slug: akamai-get-include-activations-example
- key_count: 6
  name: Akamai Get Include Available Behaviors Example
  slug: akamai-get-include-available-behaviors-example
- key_count: 6
  name: Akamai Get Include Available Criteria Example
  slug: akamai-get-include-available-criteria-example
- key_count: 6
  name: Akamai Get Include Example
  slug: akamai-get-include-example
- key_count: 6
  name: Akamai Get Include Parents Example
  slug: akamai-get-include-parents-example
- key_count: 6
  name: Akamai Get Include Validation Example
  slug: akamai-get-include-validation-example
- key_count: 6
  name: Akamai Get Include Version Example
  slug: akamai-get-include-version-example
- key_count: 6
  name: Akamai Get Include Version Rules Example
  slug: akamai-get-include-version-rules-example
- key_count: 6
  name: Akamai Get Include Versions Example
  slug: akamai-get-include-versions-example
- key_count: 6
  name: Akamai Get Includes Example
  slug: akamai-get-includes-example
- key_count: 6
  name: Akamai Get Initialize Example
  slug: akamai-get-initialize-example
- key_count: 6
  name: Akamai Get Item Example
  slug: akamai-get-item-example
- key_count: 6
  name: Akamai Get Ja4 Fingerprint Settings Example
  slug: akamai-get-ja4-fingerprint-settings-example
- key_count: 6
  name: Akamai Get Jwt Settings Example
  slug: akamai-get-jwt-settings-example
- key_count: 6
  name: Akamai Get Latest Include Version Example
  slug: akamai-get-latest-include-version-example
- key_count: 6
  name: Akamai Get Latest Property Version Example
  slug: akamai-get-latest-property-version-example
- key_count: 6
  name: Akamai Get Limits Example
  slug: akamai-get-limits-example
- key_count: 6
  name: Akamai Get Malware Policies Actions Example
  slug: akamai-get-malware-policies-actions-example
- key_count: 6
  name: Akamai Get Malware Policies Example
  slug: akamai-get-malware-policies-example
- key_count: 6
  name: Akamai Get Malware Policy Content Types Example
  slug: akamai-get-malware-policy-content-types-example
- key_count: 6
  name: Akamai Get Malware Policy Example
  slug: akamai-get-malware-policy-example
- key_count: 6
  name: Akamai Get Map Example
  slug: akamai-get-map-example
- key_count: 6
  name: Akamai Get Maps Example
  slug: akamai-get-maps-example
- key_count: 6
  name: Akamai Get Match Target Example
  slug: akamai-get-match-target-example
- key_count: 6
  name: Akamai Get Match Targets Example
  slug: akamai-get-match-targets-example
- key_count: 6
  name: Akamai Get Namespace Example
  slug: akamai-get-namespace-example
- key_count: 6
  name: Akamai Get Namespace Groups Example
  slug: akamai-get-namespace-groups-example
- key_count: 6
  name: Akamai Get Namespaces Example
  slug: akamai-get-namespaces-example
- key_count: 6
  name: Akamai Get Network List Example
  slug: akamai-get-network-list-example
- key_count: 6
  name: Akamai Get Network List History Example
  slug: akamai-get-network-list-history-example
- key_count: 6
  name: Akamai Get Network List Status Example
  slug: akamai-get-network-list-status-example
- key_count: 6
  name: Akamai Get Network Lists Example
  slug: akamai-get-network-lists-example
- key_count: 6
  name: Akamai Get Onboarding Activation Status Example
  slug: akamai-get-onboarding-activation-status-example
- key_count: 6
  name: Akamai Get Onboarding Certificate Validation Example
  slug: akamai-get-onboarding-certificate-validation-example
- key_count: 6
  name: Akamai Get Onboarding Cname Records Example
  slug: akamai-get-onboarding-cname-records-example
- key_count: 6
  name: Akamai Get Onboarding Domain Validation Example
  slug: akamai-get-onboarding-domain-validation-example
- key_count: 6
  name: Akamai Get Onboarding Example
  slug: akamai-get-onboarding-example
- key_count: 6
  name: Akamai Get Onboarding Origin Validation Example
  slug: akamai-get-onboarding-origin-validation-example
- key_count: 6
  name: Akamai Get Onboarding Settings Example
  slug: akamai-get-onboarding-settings-example
- key_count: 6
  name: Akamai Get Onboardings Example
  slug: akamai-get-onboardings-example
- key_count: 6
  name: Akamai Get Policies Attack Payload Logging Example
  slug: akamai-get-policies-attack-payload-logging-example
- key_count: 6
  name: Akamai Get Policies Example
  slug: akamai-get-policies-example
- key_count: 6
  name: Akamai Get Policies Logging Example
  slug: akamai-get-policies-logging-example
- key_count: 6
  name: Akamai Get Policies Pragma Header Example
  slug: akamai-get-policies-pragma-header-example
- key_count: 6
  name: Akamai Get Policies Request Body Example
  slug: akamai-get-policies-request-body-example
- key_count: 6
  name: Akamai Get Policy Attack Group Example
  slug: akamai-get-policy-attack-group-example
- key_count: 6
  name: Akamai Get Policy Attack Groups Example
  slug: akamai-get-policy-attack-groups-example
- key_count: 6
  name: Akamai Get Policy Cpc Example
  slug: akamai-get-policy-cpc-example
- key_count: 6
  name: Akamai Get Policy Eval Group Example
  slug: akamai-get-policy-eval-group-example
- key_count: 6
  name: Akamai Get Policy Eval Groups Example
  slug: akamai-get-policy-eval-groups-example
- key_count: 6
  name: Akamai Get Policy Eval Rule Example
  slug: akamai-get-policy-eval-rule-example
- key_count: 6
  name: Akamai Get Policy Eval Rules Example
  slug: akamai-get-policy-eval-rules-example
- key_count: 6
  name: Akamai Get Policy Example
  slug: akamai-get-policy-example
- key_count: 6
  name: Akamai Get Policy Ip Geo Firewall Example
  slug: akamai-get-policy-ip-geo-firewall-example
- key_count: 6
  name: Akamai Get Policy Mode Example
  slug: akamai-get-policy-mode-example
- key_count: 6
  name: Akamai Get Policy Penalty Box Conditions Example
  slug: akamai-get-policy-penalty-box-conditions-example
- key_count: 6
  name: Akamai Get Policy Penalty Box Example
  slug: akamai-get-policy-penalty-box-example
- key_count: 6
  name: Akamai Get Policy Protections Example
  slug: akamai-get-policy-protections-example
- key_count: 6
  name: Akamai Get Policy Rapid Rule Action Example
  slug: akamai-get-policy-rapid-rule-action-example
- key_count: 6
  name: Akamai Get Policy Rapid Rule Condition Exception Example
  slug: akamai-get-policy-rapid-rule-condition-exception-example
- key_count: 6
  name: Akamai Get Policy Rapid Rule Lock Example
  slug: akamai-get-policy-rapid-rule-lock-example
- key_count: 6
  name: Akamai Get Policy Rapid Rules Action Example
  slug: akamai-get-policy-rapid-rules-action-example
- key_count: 6
  name: Akamai Get Policy Rapid Rules Example
  slug: akamai-get-policy-rapid-rules-example
- key_count: 6
  name: Akamai Get Policy Rapid Rules Status Example
  slug: akamai-get-policy-rapid-rules-status-example
- key_count: 6
  name: Akamai Get Policy Rules Example
  slug: akamai-get-policy-rules-example
- key_count: 6
  name: Akamai Get Policy Slow Post Example
  slug: akamai-get-policy-slow-post-example
- key_count: 6
  name: Akamai Get Product Mapping Use Cases Example
  slug: akamai-get-product-mapping-use-cases-example
- key_count: 6
  name: Akamai Get Products Example
  slug: akamai-get-products-example
- key_count: 6
  name: Akamai Get Properties Example
  slug: akamai-get-properties-example
- key_count: 6
  name: Akamai Get Property Activation Example
  slug: akamai-get-property-activation-example
- key_count: 6
  name: Akamai Get Property Activations Example
  slug: akamai-get-property-activations-example
- key_count: 6
  name: Akamai Get Property Example
  slug: akamai-get-property-example
- key_count: 6
  name: Akamai Get Property Hostname Activation Example
  slug: akamai-get-property-hostname-activation-example
- key_count: 6
  name: Akamai Get Property Hostname Activations Example
  slug: akamai-get-property-hostname-activations-example
- key_count: 6
  name: Akamai Get Property Hostnames Diff Example
  slug: akamai-get-property-hostnames-diff-example
- key_count: 6
  name: Akamai Get Property Hostnames Example
  slug: akamai-get-property-hostnames-example
- key_count: 6
  name: Akamai Get Property Version Example
  slug: akamai-get-property-version-example
- key_count: 6
  name: Akamai Get Property Version Hostnames Example
  slug: akamai-get-property-version-hostnames-example
- key_count: 6
  name: Akamai Get Property Version Includes Example
  slug: akamai-get-property-version-includes-example
- key_count: 6
  name: Akamai Get Property Version Rules Example
  slug: akamai-get-property-version-rules-example
- key_count: 6
  name: Akamai Get Property Versions Example
  slug: akamai-get-property-versions-example
- key_count: 6
  name: Akamai Get Rate Policies Actions Example
  slug: akamai-get-rate-policies-actions-example
- key_count: 6
  name: Akamai Get Rate Policies Example
  slug: akamai-get-rate-policies-example
- key_count: 6
  name: Akamai Get Rate Policy Example
  slug: akamai-get-rate-policy-example
- key_count: 6
  name: Akamai Get Recommendations Example
  slug: akamai-get-recommendations-example
- key_count: 6
  name: Akamai Get Recommendations Rule Example
  slug: akamai-get-recommendations-rule-example
- key_count: 6
  name: Akamai Get Report Example
  slug: akamai-get-report-example
- key_count: 6
  name: Akamai Get Reporting Group Example
  slug: akamai-get-reporting-group-example
- key_count: 6
  name: Akamai Get Reporting Group Products Example
  slug: akamai-get-reporting-group-products-example
- key_count: 6
  name: Akamai Get Reporting Groups Example
  slug: akamai-get-reporting-groups-example
- key_count: 6
  name: Akamai Get Reporting Groups Watermark Limits Example
  slug: akamai-get-reporting-groups-watermark-limits-example
- key_count: 6
  name: Akamai Get Reports Example
  slug: akamai-get-reports-example
- key_count: 6
  name: Akamai Get Reputation Analysis Example
  slug: akamai-get-reputation-analysis-example
- key_count: 6
  name: Akamai Get Reputation Profile Action Example
  slug: akamai-get-reputation-profile-action-example
- key_count: 6
  name: Akamai Get Reputation Profile Example
  slug: akamai-get-reputation-profile-example
- key_count: 6
  name: Akamai Get Reputation Profiles Actions Example
  slug: akamai-get-reputation-profiles-actions-example
- key_count: 6
  name: Akamai Get Reputation Profiles Example
  slug: akamai-get-reputation-profiles-example
- key_count: 6
  name: Akamai Get Resource Tiers Example
  slug: akamai-get-resource-tiers-example
- key_count: 6
  name: Akamai Get Revision Activations Example
  slug: akamai-get-revision-activations-example
- key_count: 6
  name: Akamai Get Revision Bom Example
  slug: akamai-get-revision-bom-example
- key_count: 6
  name: Akamai Get Revision Example
  slug: akamai-get-revision-example
- key_count: 6
  name: Akamai Get Revisions Example
  slug: akamai-get-revisions-example
- key_count: 6
  name: Akamai Get Routing Settings Example
  slug: akamai-get-routing-settings-example
- key_count: 6
  name: Akamai Get Rule Condition Exception Example
  slug: akamai-get-rule-condition-exception-example
- key_count: 6
  name: Akamai Get Rule Example
  slug: akamai-get-rule-example
- key_count: 6
  name: Akamai Get Rule Formats Example
  slug: akamai-get-rule-formats-example
- key_count: 6
  name: Akamai Get Rules Threat Intel Example
  slug: akamai-get-rules-threat-intel-example
- key_count: 6
  name: Akamai Get Rules Upgrade Details Example
  slug: akamai-get-rules-upgrade-details-example
- key_count: 6
  name: Akamai Get Sandbox Example
  slug: akamai-get-sandbox-example
- key_count: 6
  name: Akamai Get Sandbox Properties Example
  slug: akamai-get-sandbox-properties-example
- key_count: 6
  name: Akamai Get Sandbox Properties Rules Example
  slug: akamai-get-sandbox-properties-rules-example
- key_count: 6
  name: Akamai Get Sandbox Property Example
  slug: akamai-get-sandbox-property-example
- key_count: 6
  name: Akamai Get Sandboxes Example
  slug: akamai-get-sandboxes-example
- key_count: 6
  name: Akamai Get Schemas Product Rule Format Example
  slug: akamai-get-schemas-product-rule-format-example
- key_count: 6
  name: Akamai Get Schemas Request Filename Example
  slug: akamai-get-schemas-request-filename-example
- key_count: 6
  name: Akamai Get Secure Token Example
  slug: akamai-get-secure-token-example
- key_count: 6
  name: Akamai Get Security Coverage Example
  slug: akamai-get-security-coverage-example
- key_count: 6
  name: Akamai Get Selectable Hostnames Example
  slug: akamai-get-selectable-hostnames-example
- key_count: 6
  name: Akamai Get Selectable Hostnames Per Config Example
  slug: akamai-get-selectable-hostnames-per-config-example
- key_count: 6
  name: Akamai Get Selected Hostnames Eval Hostnames Example
  slug: akamai-get-selected-hostnames-eval-hostnames-example
- key_count: 6
  name: Akamai Get Selected Hostnames Example
  slug: akamai-get-selected-hostnames-example
- key_count: 6
  name: Akamai Get Selected Hostnames Per Policy Example
  slug: akamai-get-selected-hostnames-per-policy-example
- key_count: 6
  name: Akamai Get Siem Definitions Example
  slug: akamai-get-siem-definitions-example
- key_count: 6
  name: Akamai Get Siem Example
  slug: akamai-get-siem-example
- key_count: 6
  name: Akamai Get Subscribed Example
  slug: akamai-get-subscribed-example
- key_count: 6
  name: Akamai Get Subscription Feature Example
  slug: akamai-get-subscription-feature-example
- key_count: 6
  name: Akamai Get Token Example
  slug: akamai-get-token-example
- key_count: 6
  name: Akamai Get Tokens Example
  slug: akamai-get-tokens-example
- key_count: 6
  name: Akamai Get Url Protection Policies Actions Example
  slug: akamai-get-url-protection-policies-actions-example
- key_count: 6
  name: Akamai Get Url Protection Policies Example
  slug: akamai-get-url-protection-policies-example
- key_count: 6
  name: Akamai Get Url Protection Policy Example
  slug: akamai-get-url-protection-policy-example
- key_count: 6
  name: Akamai Get User Entitlements Example
  slug: akamai-get-user-entitlements-example
- key_count: 6
  name: Akamai Get Version Details Example
  slug: akamai-get-version-details-example
- key_count: 6
  name: Akamai Get Version Example
  slug: akamai-get-version-example
- key_count: 6
  name: Akamai Get Version Notes Example
  slug: akamai-get-version-notes-example
- key_count: 6
  name: Akamai Get Version Number Example
  slug: akamai-get-version-number-example
- key_count: 6
  name: Akamai Get Versions Example
  slug: akamai-get-versions-example
- key_count: 6
  name: Akamai Get Waf Policy Ruleset Composite Example
  slug: akamai-get-waf-policy-ruleset-composite-example
- key_count: 6
  name: Akamai Patch Endpoint Version Pii Status Example
  slug: akamai-patch-endpoint-version-pii-status-example
- key_count: 6
  name: Akamai Patch Include Version Rules Example
  slug: akamai-patch-include-version-rules-example
- key_count: 6
  name: Akamai Patch Property Hostnames Example
  slug: akamai-patch-property-hostnames-example
- key_count: 6
  name: Akamai Patch Property Version Hostnames Example
  slug: akamai-patch-property-version-hostnames-example
- key_count: 6
  name: Akamai Patch Property Version Rules Example
  slug: akamai-patch-property-version-rules-example
- key_count: 6
  name: Akamai Patch Waf Policy Ruleset Composite Example
  slug: akamai-patch-waf-policy-ruleset-composite-example
- key_count: 6
  name: Akamai Post Activations Example
  slug: akamai-post-activations-example
- key_count: 6
  name: Akamai Post Api Endpoint Resource Example
  slug: akamai-post-api-endpoint-resource-example
- key_count: 6
  name: Akamai Post Behavioral Ddos Profile Example
  slug: akamai-post-behavioral-ddos-profile-example
- key_count: 6
  name: Akamai Post Bulk Activations Example
  slug: akamai-post-bulk-activations-example
- key_count: 6
  name: Akamai Post Bulk Patch Example
  slug: akamai-post-bulk-patch-example
- key_count: 6
  name: Akamai Post Bulk Search Example
  slug: akamai-post-bulk-search-example
- key_count: 6
  name: Akamai Post Bulk Search Synch Example
  slug: akamai-post-bulk-search-synch-example
- key_count: 6
  name: Akamai Post Bulk Version Example
  slug: akamai-post-bulk-version-example
- key_count: 6
  name: Akamai Post Category Example
  slug: akamai-post-category-example
- key_count: 6
  name: Akamai Post Certificate Challenges Example
  slug: akamai-post-certificate-challenges-example
- key_count: 6
  name: Akamai Post Challenge Action Example
  slug: akamai-post-challenge-action-example
- key_count: 6
  name: Akamai Post Change Allowed Input Param Example
  slug: akamai-post-change-allowed-input-param-example
- key_count: 6
  name: Akamai Post Config Custom Rules Example
  slug: akamai-post-config-custom-rules-example
- key_count: 6
  name: Akamai Post Config Custom Rules Usage Example
  slug: akamai-post-config-custom-rules-usage-example
- key_count: 6
  name: Akamai Post Config Example
  slug: akamai-post-config-example
- key_count: 6
  name: Akamai Post Config Versions Diff Example
  slug: akamai-post-config-versions-diff-example
- key_count: 6
  name: Akamai Post Config Versions Example
  slug: akamai-post-config-versions-example
- key_count: 6
  name: Akamai Post Cpcodes Example
  slug: akamai-post-cpcodes-example
- key_count: 6
  name: Akamai Post Custom Deny Example
  slug: akamai-post-custom-deny-example
- key_count: 6
  name: Akamai Post Deactivations Example
  slug: akamai-post-deactivations-example
- key_count: 6
  name: Akamai Post Delete Cpcode Example
  slug: akamai-post-delete-cpcode-example
- key_count: 6
  name: Akamai Post Delete Tag Example
  slug: akamai-post-delete-tag-example
- key_count: 6
  name: Akamai Post Delete Url Example
  slug: akamai-post-delete-url-example
- key_count: 6
  name: Akamai Post Edgehostnames Example
  slug: akamai-post-edgehostnames-example
- key_count: 6
  name: Akamai Post Endpoint Clone Example
  slug: akamai-post-endpoint-clone-example
- key_count: 6
  name: Akamai Post Endpoint Hide Example
  slug: akamai-post-endpoint-hide-example
- key_count: 6
  name: Akamai Post Endpoint Show Example
  slug: akamai-post-endpoint-show-example
- key_count: 6
  name: Akamai Post Endpoint Version Activate Example
  slug: akamai-post-endpoint-version-activate-example
- key_count: 6
  name: Akamai Post Endpoint Version Clone Example
  slug: akamai-post-endpoint-version-clone-example
- key_count: 6
  name: Akamai Post Endpoint Version Deactivate Example
  slug: akamai-post-endpoint-version-deactivate-example
- key_count: 6
  name: Akamai Post Endpoint Version File Example
  slug: akamai-post-endpoint-version-file-example
- key_count: 6
  name: Akamai Post Endpoint Version Hide Example
  slug: akamai-post-endpoint-version-hide-example
- key_count: 6
  name: Akamai Post Endpoint Version Pii Settings Example
  slug: akamai-post-endpoint-version-pii-settings-example
- key_count: 6
  name: Akamai Post Endpoint Version Pii Status From Register Form Example
  slug: akamai-post-endpoint-version-pii-status-from-register-form-example
- key_count: 6
  name: Akamai Post Endpoint Version Piis Parameter Example
  slug: akamai-post-endpoint-version-piis-parameter-example
- key_count: 6
  name: Akamai Post Endpoints Example
  slug: akamai-post-endpoints-example
- key_count: 6
  name: Akamai Post Endpoints File Example
  slug: akamai-post-endpoints-file-example
- key_count: 6
  name: Akamai Post Endpoints Verify Secure Connection Example
  slug: akamai-post-endpoints-verify-secure-connection-example
- key_count: 6
  name: Akamai Post Enrollment Example
  slug: akamai-post-enrollment-example
- key_count: 6
  name: Akamai Post Export Config Version Async Task Example
  slug: akamai-post-export-config-version-async-task-example
- key_count: 6
  name: Akamai Post Id Clone Example
  slug: akamai-post-id-clone-example
- key_count: 6
  name: Akamai Post Ids Example
  slug: akamai-post-ids-example
- key_count: 6
  name: Akamai Post Include Activation Example
  slug: akamai-post-include-activation-example
- key_count: 6
  name: Akamai Post Include Versions Example
  slug: akamai-post-include-versions-example
- key_count: 6
  name: Akamai Post Includes Example
  slug: akamai-post-includes-example
- key_count: 6
  name: Akamai Post Invalidate Cpcode Example
  slug: akamai-post-invalidate-cpcode-example
- key_count: 6
  name: Akamai Post Invalidate Tag Example
  slug: akamai-post-invalidate-tag-example
- key_count: 6
  name: Akamai Post Invalidate Url Example
  slug: akamai-post-invalidate-url-example
- key_count: 6
  name: Akamai Post Malware Policies Example
  slug: akamai-post-malware-policies-example
- key_count: 6
  name: Akamai Post Map Acknowledge Example
  slug: akamai-post-map-acknowledge-example
- key_count: 6
  name: Akamai Post Match Targets Example
  slug: akamai-post-match-targets-example
- key_count: 6
  name: Akamai Post Namespace Example
  slug: akamai-post-namespace-example
- key_count: 6
  name: Akamai Post Network List Activate Example
  slug: akamai-post-network-list-activate-example
- key_count: 6
  name: Akamai Post Network List Append Example
  slug: akamai-post-network-list-append-example
- key_count: 6
  name: Akamai Post Network Lists Example
  slug: akamai-post-network-lists-example
- key_count: 6
  name: Akamai Post Notifications Subscribe Example
  slug: akamai-post-notifications-subscribe-example
- key_count: 6
  name: Akamai Post Notifications Unsubscribe Example
  slug: akamai-post-notifications-unsubscribe-example
- key_count: 6
  name: Akamai Post Onboarding Activation Example
  slug: akamai-post-onboarding-activation-example
- key_count: 6
  name: Akamai Post Onboarding Certificate Validation Example
  slug: akamai-post-onboarding-certificate-validation-example
- key_count: 6
  name: Akamai Post Onboarding Domain Validation Example
  slug: akamai-post-onboarding-domain-validation-example
- key_count: 6
  name: Akamai Post Onboarding Example
  slug: akamai-post-onboarding-example
- key_count: 6
  name: Akamai Post Onboarding Origin Validation Example
  slug: akamai-post-onboarding-origin-validation-example
- key_count: 6
  name: Akamai Post Policy Eval Example
  slug: akamai-post-policy-eval-example
- key_count: 6
  name: Akamai Post Policy Example
  slug: akamai-post-policy-example
- key_count: 6
  name: Akamai Post Properties Example
  slug: akamai-post-properties-example
- key_count: 6
  name: Akamai Post Property Activations Example
  slug: akamai-post-property-activations-example
- key_count: 6
  name: Akamai Post Property Versions Example
  slug: akamai-post-property-versions-example
- key_count: 6
  name: Akamai Post Rate Limit Status Example
  slug: akamai-post-rate-limit-status-example
- key_count: 6
  name: Akamai Post Rate Policies Example
  slug: akamai-post-rate-policies-example
- key_count: 6
  name: Akamai Post Recommendations Example
  slug: akamai-post-recommendations-example
- key_count: 6
  name: Akamai Post Reporting Groups Example
  slug: akamai-post-reporting-groups-example
- key_count: 6
  name: Akamai Post Reputation Profiles Example
  slug: akamai-post-reputation-profiles-example
- key_count: 6
  name: Akamai Post Resource Example
  slug: akamai-post-resource-example
- key_count: 6
  name: Akamai Post Revision Activations Example
  slug: akamai-post-revision-activations-example
- key_count: 6
  name: Akamai Post Revision Compare Example
  slug: akamai-post-revision-compare-example
- key_count: 6
  name: Akamai Post Revision Pin Example
  slug: akamai-post-revision-pin-example
- key_count: 6
  name: Akamai Post Revision Unpin Example
  slug: akamai-post-revision-unpin-example
- key_count: 6
  name: Akamai Post Rollback To Previous Active Version Example
  slug: akamai-post-rollback-to-previous-active-version-example
- key_count: 6
  name: Akamai Post Sandbox Clone Example
  slug: akamai-post-sandbox-clone-example
- key_count: 6
  name: Akamai Post Sandbox Example
  slug: akamai-post-sandbox-example
- key_count: 6
  name: Akamai Post Sandbox Properties Example
  slug: akamai-post-sandbox-properties-example
- key_count: 6
  name: Akamai Post Sandbox Rotate Jwt Example
  slug: akamai-post-sandbox-rotate-jwt-example
- key_count: 6
  name: Akamai Post Search Find By Value Example
  slug: akamai-post-search-find-by-value-example
- key_count: 6
  name: Akamai Post Secure Token Example
  slug: akamai-post-secure-token-example
- key_count: 6
  name: Akamai Post Skip Onboarding Origin Validation Example
  slug: akamai-post-skip-onboarding-origin-validation-example
- key_count: 6
  name: Akamai Post Subscribe Example
  slug: akamai-post-subscribe-example
- key_count: 6
  name: Akamai Post Subscription Feature Example
  slug: akamai-post-subscription-feature-example
- key_count: 6
  name: Akamai Post Tokens Example
  slug: akamai-post-tokens-example
- key_count: 6
  name: Akamai Post Unsubscribe Example
  slug: akamai-post-unsubscribe-example
- key_count: 6
  name: Akamai Post Url Protection Policies Example
  slug: akamai-post-url-protection-policies-example
- key_count: 6
  name: Akamai Post Validate Onboarding Cname Records Example
  slug: akamai-post-validate-onboarding-cname-records-example
- key_count: 6
  name: Akamai Post Validations Example
  slug: akamai-post-validations-example
- key_count: 6
  name: Akamai Post Version Show Example
  slug: akamai-post-version-show-example
- key_count: 6
  name: Akamai Post Versions Example
  slug: akamai-post-versions-example
- key_count: 6
  name: Akamai Put Advanced Settings Attack Payload Logging Example
  slug: akamai-put-advanced-settings-attack-payload-logging-example
- key_count: 6
  name: Akamai Put Advanced Settings Cookie Settings Example
  slug: akamai-put-advanced-settings-cookie-settings-example
- key_count: 6
  name: Akamai Put Advanced Settings Logging Example
  slug: akamai-put-advanced-settings-logging-example
- key_count: 6
  name: Akamai Put Advanced Settings Pii Learning Example
  slug: akamai-put-advanced-settings-pii-learning-example
- key_count: 6
  name: Akamai Put Advanced Settings Pragma Header Example
  slug: akamai-put-advanced-settings-pragma-header-example
- key_count: 6
  name: Akamai Put Advanced Settings Prefetch Example
  slug: akamai-put-advanced-settings-prefetch-example
- key_count: 6
  name: Akamai Put Advanced Settings Request Body Example
  slug: akamai-put-advanced-settings-request-body-example
- key_count: 6
  name: Akamai Put Api Privacy Settings Example
  slug: akamai-put-api-privacy-settings-example
- key_count: 6
  name: Akamai Put Api Request Constraints Api Example
  slug: akamai-put-api-request-constraints-api-example
- key_count: 6
  name: Akamai Put Api Request Constraints Example
  slug: akamai-put-api-request-constraints-example
- key_count: 6
  name: Akamai Put Api Visibility Example
  slug: akamai-put-api-visibility-example
- key_count: 6
  name: Akamai Put Attack Group Condition Exception Example
  slug: akamai-put-attack-group-condition-exception-example
- key_count: 6
  name: Akamai Put Attack Group Example
  slug: akamai-put-attack-group-example
- key_count: 6
  name: Akamai Put Auth Database Example
  slug: akamai-put-auth-database-example
- key_count: 6
  name: Akamai Put Behavioral Ddos Profile Action Example
  slug: akamai-put-behavioral-ddos-profile-action-example
- key_count: 6
  name: Akamai Put Behavioral Ddos Profile Example
  slug: akamai-put-behavioral-ddos-profile-example
- key_count: 6
  name: Akamai Put Bypass Network Lists Example
  slug: akamai-put-bypass-network-lists-example
- key_count: 6
  name: Akamai Put Bypass Network Lists Per Policy Example
  slug: akamai-put-bypass-network-lists-per-policy-example
- key_count: 6
  name: Akamai Put Cache Settings Example
  slug: akamai-put-cache-settings-example
- key_count: 6
  name: Akamai Put Category Example
  slug: akamai-put-category-example
- key_count: 6
  name: Akamai Put Challenge Action Example
  slug: akamai-put-challenge-action-example
- key_count: 6
  name: Akamai Put Change Deployment Schedule Example
  slug: akamai-put-change-deployment-schedule-example
- key_count: 6
  name: Akamai Put Client Settings Example
  slug: akamai-put-client-settings-example
- key_count: 6
  name: Akamai Put Condition Exception Example
  slug: akamai-put-condition-exception-example
- key_count: 6
  name: Akamai Put Config Custom Rule Example
  slug: akamai-put-config-custom-rule-example
- key_count: 6
  name: Akamai Put Config Example
  slug: akamai-put-config-example
- key_count: 6
  name: Akamai Put Cors Settings Example
  slug: akamai-put-cors-settings-example
- key_count: 6
  name: Akamai Put Cpcode Example
  slug: akamai-put-cpcode-example
- key_count: 6
  name: Akamai Put Custom Deny Example
  slug: akamai-put-custom-deny-example
- key_count: 6
  name: Akamai Put Custom Rule Example
  slug: akamai-put-custom-rule-example
- key_count: 6
  name: Akamai Put Endpoint Version Example
  slug: akamai-put-endpoint-version-example
- key_count: 6
  name: Akamai Put Enrollment Example
  slug: akamai-put-enrollment-example
- key_count: 6
  name: Akamai Put Error Response Setting Example
  slug: akamai-put-error-response-setting-example
- key_count: 6
  name: Akamai Put Eval Group Condition Exception Example
  slug: akamai-put-eval-group-condition-exception-example
- key_count: 6
  name: Akamai Put Eval Group Example
  slug: akamai-put-eval-group-example
- key_count: 6
  name: Akamai Put Eval Hostnames Example
  slug: akamai-put-eval-hostnames-example
- key_count: 6
  name: Akamai Put Eval Policy Penalty Box Conditions Example
  slug: akamai-put-eval-policy-penalty-box-conditions-example
- key_count: 6
  name: Akamai Put Eval Policy Penalty Box Example
  slug: akamai-put-eval-policy-penalty-box-example
- key_count: 6
  name: Akamai Put Evasive Path Match Example
  slug: akamai-put-evasive-path-match-example
- key_count: 6
  name: Akamai Put Evasive Path Match Per Config Example
  slug: akamai-put-evasive-path-match-per-config-example
- key_count: 6
  name: Akamai Put Get Error Responses Type Example
  slug: akamai-put-get-error-responses-type-example
- key_count: 6
  name: Akamai Put Google Recaptcha Secret Key Example
  slug: akamai-put-google-recaptcha-secret-key-example
- key_count: 6
  name: Akamai Put Graphql Settings Example
  slug: akamai-put-graphql-settings-example
- key_count: 6
  name: Akamai Put Gzip Settings Example
  slug: akamai-put-gzip-settings-example
- key_count: 6
  name: Akamai Put Id Example
  slug: akamai-put-id-example
- key_count: 6
  name: Akamai Put Include Version Rules Example
  slug: akamai-put-include-version-rules-example
- key_count: 6
  name: Akamai Put Initialize Example
  slug: akamai-put-initialize-example
- key_count: 6
  name: Akamai Put Item Example
  slug: akamai-put-item-example
- key_count: 6
  name: Akamai Put Ja4 Fingerprint Settings Example
  slug: akamai-put-ja4-fingerprint-settings-example
- key_count: 6
  name: Akamai Put Jwt Settings Example
  slug: akamai-put-jwt-settings-example
- key_count: 6
  name: Akamai Put Malware Policy Action Example
  slug: akamai-put-malware-policy-action-example
- key_count: 6
  name: Akamai Put Malware Policy Example
  slug: akamai-put-malware-policy-example
- key_count: 6
  name: Akamai Put Match Target Example
  slug: akamai-put-match-target-example
- key_count: 6
  name: Akamai Put Match Targets Sequence Example
  slug: akamai-put-match-targets-sequence-example
- key_count: 6
  name: Akamai Put Namespace Example
  slug: akamai-put-namespace-example
- key_count: 6
  name: Akamai Put Network List Details Example
  slug: akamai-put-network-list-details-example
- key_count: 6
  name: Akamai Put Network List Elements Example
  slug: akamai-put-network-list-elements-example
- key_count: 6
  name: Akamai Put Network List Example
  slug: akamai-put-network-list-example
- key_count: 6
  name: Akamai Put Onboarding Settings Example
  slug: akamai-put-onboarding-settings-example
- key_count: 6
  name: Akamai Put Policies Attack Payload Logging Example
  slug: akamai-put-policies-attack-payload-logging-example
- key_count: 6
  name: Akamai Put Policies Logging Example
  slug: akamai-put-policies-logging-example
- key_count: 6
  name: Akamai Put Policies Pragma Header Example
  slug: akamai-put-policies-pragma-header-example
- key_count: 6
  name: Akamai Put Policies Request Body Example
  slug: akamai-put-policies-request-body-example
- key_count: 6
  name: Akamai Put Policy Cpc Example
  slug: akamai-put-policy-cpc-example
- key_count: 6
  name: Akamai Put Policy Eval Rule Example
  slug: akamai-put-policy-eval-rule-example
- key_count: 6
  name: Akamai Put Policy Example
  slug: akamai-put-policy-example
- key_count: 6
  name: Akamai Put Policy Ip Geo Firewall Example
  slug: akamai-put-policy-ip-geo-firewall-example
- key_count: 6
  name: Akamai Put Policy Mode Example
  slug: akamai-put-policy-mode-example
- key_count: 6
  name: Akamai Put Policy Penalty Box Conditions Example
  slug: akamai-put-policy-penalty-box-conditions-example
- key_count: 6
  name: Akamai Put Policy Penalty Box Example
  slug: akamai-put-policy-penalty-box-example
- key_count: 6
  name: Akamai Put Policy Protections Example
  slug: akamai-put-policy-protections-example
- key_count: 6
  name: Akamai Put Policy Rapid Rule Action Example
  slug: akamai-put-policy-rapid-rule-action-example
- key_count: 6
  name: Akamai Put Policy Rapid Rule Condition Exception Example
  slug: akamai-put-policy-rapid-rule-condition-exception-example
- key_count: 6
  name: Akamai Put Policy Rapid Rule Lock Example
  slug: akamai-put-policy-rapid-rule-lock-example
- key_count: 6
  name: Akamai Put Policy Rapid Rules Action Example
  slug: akamai-put-policy-rapid-rules-action-example
- key_count: 6
  name: Akamai Put Policy Rapid Rules Status Example
  slug: akamai-put-policy-rapid-rules-status-example
- key_count: 6
  name: Akamai Put Policy Rules Example
  slug: akamai-put-policy-rules-example
- key_count: 6
  name: Akamai Put Policy Slow Post Example
  slug: akamai-put-policy-slow-post-example
- key_count: 6
  name: Akamai Put Property Version Hostnames Example
  slug: akamai-put-property-version-hostnames-example
- key_count: 6
  name: Akamai Put Property Version Rules Example
  slug: akamai-put-property-version-rules-example
- key_count: 6
  name: Akamai Put Protect Eval Hostnames Example
  slug: akamai-put-protect-eval-hostnames-example
- key_count: 6
  name: Akamai Put Protect Eval Hostnames Per Policy Example
  slug: akamai-put-protect-eval-hostnames-per-policy-example
- key_count: 6
  name: Akamai Put Rate Policy Action Example
  slug: akamai-put-rate-policy-action-example
- key_count: 6
  name: Akamai Put Rate Policy Evaluation Example
  slug: akamai-put-rate-policy-evaluation-example
- key_count: 6
  name: Akamai Put Rate Policy Example
  slug: akamai-put-rate-policy-example
- key_count: 6
  name: Akamai Put Reauthorize Namespace Example
  slug: akamai-put-reauthorize-namespace-example
- key_count: 6
  name: Akamai Put Reporting Group Example
  slug: akamai-put-reporting-group-example
- key_count: 6
  name: Akamai Put Reputation Analysis Example
  slug: akamai-put-reputation-analysis-example
- key_count: 6
  name: Akamai Put Reputation Profile Action Example
  slug: akamai-put-reputation-profile-action-example
- key_count: 6
  name: Akamai Put Reputation Profile Example
  slug: akamai-put-reputation-profile-example
- key_count: 6
  name: Akamai Put Routing Settings Example
  slug: akamai-put-routing-settings-example
- key_count: 6
  name: Akamai Put Rule Condition Exception Example
  slug: akamai-put-rule-condition-exception-example
- key_count: 6
  name: Akamai Put Rule Example
  slug: akamai-put-rule-example
- key_count: 6
  name: Akamai Put Rules Threat Intel Example
  slug: akamai-put-rules-threat-intel-example
- key_count: 6
  name: Akamai Put Sandbox Edgeworker Example
  slug: akamai-put-sandbox-edgeworker-example
- key_count: 6
  name: Akamai Put Sandbox Example
  slug: akamai-put-sandbox-example
- key_count: 6
  name: Akamai Put Sandbox Properties Rules Example
  slug: akamai-put-sandbox-properties-rules-example
- key_count: 6
  name: Akamai Put Sandbox Property Example
  slug: akamai-put-sandbox-property-example
- key_count: 6
  name: Akamai Put Selected Eval Hostnames Example
  slug: akamai-put-selected-eval-hostnames-example
- key_count: 6
  name: Akamai Put Selected Hostnames Example
  slug: akamai-put-selected-hostnames-example
- key_count: 6
  name: Akamai Put Selected Hostnames Per Config Example
  slug: akamai-put-selected-hostnames-per-config-example
- key_count: 6
  name: Akamai Put Siem Example
  slug: akamai-put-siem-example
- key_count: 6
  name: Akamai Put Url Protection Policy Action Example
  slug: akamai-put-url-protection-policy-action-example
- key_count: 6
  name: Akamai Put Url Protection Policy Example
  slug: akamai-put-url-protection-policy-example
- key_count: 6
  name: Akamai Put Version Notes Example
  slug: akamai-put-version-notes-example
- key_count: 6
  name: Akamai Put Version Resource Example
  slug: akamai-put-version-resource-example
features:
- 'Akamai (CDN + Cloud + Security): hundreds of services across CDN + Edge + Cloud'
- 'Detailed pricing: see https://www.akamai.com/products/pricing'
- 'Service: Akamai CDN'
- 'Service: Akamai Image & Video Manager'
- 'Service: Akamai Edge Workers (serverless)'
- 'Service: Akamai App & API Protector (WAF + DDoS + Bot)'
- 'Service: Akamai Cloud Computing (formerly Linode)'
- 'Service: Akamai Connected Cloud'
- 'Service: Akamai mPulse (RUM)'
- 'Service: Akamai DNS'
- 'Service: Akamai NetStorage'
finops:
- has_sources: true
  method: generated
  name: Akamai Finops
  primary_unit: ''
  service_category: CDN + Edge + Cloud
  slug: akamai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/akamai.png
integrations:
- description: Official Akamai Terraform provider for infrastructure-as-code management of Akamai configurations.
  name: Terraform
- description: CI/CD integration for deploying Akamai configurations and properties via GitHub Actions.
  name: GitHub Actions
- description: DataStream and SIEM integration for streaming Akamai logs to Splunk for analysis.
  name: Splunk
- description: Cloud connectivity between Akamai edge and AWS origins for accelerated cloud delivery.
  name: AWS
json_schemas:
- name: attack-payload-logging-get-200
  property_count: 3
  slug: akamai-attack-payload-logging-get-200
- name: attack-payload-logging-put-200
  property_count: 3
  slug: akamai-attack-payload-logging-put-200
- name: attack-payload-logging-put
  property_count: 3
  slug: akamai-attack-payload-logging-put
- name: attack-payload-logging
  property_count: 1
  slug: akamai-attack-payload-logging
- name: NetworkListCondition
  property_count: 4
  slug: akamai-behavioral-ddos-bypass-client-list-condition
- name: RequestHeaderCondition
  property_count: 7
  slug: akamai-behavioral-ddos-bypass-request-header-condition
- name: behavioral-ddos-host-path-exception
  property_count: 2
  slug: akamai-behavioral-ddos-host-path-exception
- name: behavioral-ddos-profile
  property_count: 16
  slug: akamai-behavioral-ddos-profile
- name: behavioral-ddos-profiles
  property_count: 1
  slug: akamai-behavioral-ddos-profiles
- name: behavioral-ddos-sensitivity-override
  property_count: 3
  slug: akamai-behavioral-ddos-sensitivity-override
- name: behavioral-ddos-suspend
  property_count: 3
  slug: akamai-behavioral-ddos-suspend
- name: bypass-network-lists-get
  property_count: 1
  slug: akamai-bypass-network-lists-get
- name: bypass-network-lists-put
  property_count: 1
  slug: akamai-bypass-network-lists-put
- name: ClientReputationCondition
  property_count: 5
  slug: akamai-client-reputation-condition
- name: config-clone-post
  property_count: 2
  slug: akamai-config-clone-post
- name: config-custom-rules-usage-request
  property_count: 1
  slug: akamai-config-custom-rules-usage-request
- name: config-custom-rules-usage-response
  property_count: 1
  slug: akamai-config-custom-rules-usage-response
- name: config-get
  property_count: 7
  slug: akamai-config-get
- name: config-post
  property_count: 8
  slug: akamai-config-post
- name: config-rename
  property_count: 2
  slug: akamai-config-rename
- name: configs-get
  property_count: 1
  slug: akamai-configs-get
- name: cookie-settings
  property_count: 2
  slug: akamai-cookie-settings
- name: custom-denies
  property_count: 1
  slug: akamai-custom-denies
- name: custom-deny
  property_count: 4
  slug: akamai-custom-deny
- name: custom-rule
  property_count: 16
  slug: akamai-custom-rule
- name: custom-rules
  property_count: 1
  slug: akamai-custom-rules
- name: effectiveTimePeriod
  property_count: 3
  slug: akamai-effectivetimeperiod
- name: evasive-path-match-get-200
  property_count: 1
  slug: akamai-evasive-path-match-get-200
- name: evasive-path-match-put-200
  property_count: 1
  slug: akamai-evasive-path-match-put-200
- name: evasive-path-match-put
  property_count: 1
  slug: akamai-evasive-path-match-put
- name: header-logging-get-200
  property_count: 4
  slug: akamai-header-logging-get-200
- name: header-logging-put-200
  property_count: 4
  slug: akamai-header-logging-put-200
- name: header-logging-put
  property_count: 4
  slug: akamai-header-logging-put
- name: host-info-in-config
  property_count: 6
  slug: akamai-host-info-in-config
- name: hostname-coverage-match-target-get-200
  property_count: 1
  slug: akamai-hostname-coverage-match-target-get-200
- name: hostname-coverage-match-target
  property_count: 16
  slug: akamai-hostname-coverage-match-target
- name: hostname-coverage-overlapping-get-200
  property_count: 1
  slug: akamai-hostname-coverage-overlapping-get-200
- name: hostname-object
  property_count: 6
  slug: akamai-hostname-object
- name: hostnames
  property_count: 2
  slug: akamai-hostnames
- name: http-problem-details-nested
  property_count: 0
  slug: akamai-http-problem-details-nested
- name: http-problem-details
  property_count: 6
  slug: akamai-http-problem-details
- name: ja4-client-tls-fingerprint-get-200
  property_count: 1
  slug: akamai-ja4-client-tls-fingerprint-get-200
- name: ja4-client-tls-fingerprint-put-200
  property_count: 1
  slug: akamai-ja4-client-tls-fingerprint-put-200
- name: ja4-client-tls-fingerprint-put
  property_count: 1
  slug: akamai-ja4-client-tls-fingerprint-put
- name: logging-header-setting
  property_count: 2
  slug: akamai-logging-header-setting
- name: logging-option
  property_count: 3
  slug: akamai-logging-option
- name: malware-policies-content-types
  property_count: 1
  slug: akamai-malware-policies-content-types
- name: malware-policies
  property_count: 1
  slug: akamai-malware-policies
- name: malware-policy
  property_count: 9
  slug: akamai-malware-policy
- name: match-target
  property_count: 16
  slug: akamai-match-target
- name: match-targets
  property_count: 1
  slug: akamai-match-targets
- name: match-targets-sequence
  property_count: 2
  slug: akamai-match-targets-sequence
- name: overlap-config
  property_count: 6
  slug: akamai-overlap-config
- name: pii-learning
  property_count: 1
  slug: akamai-pii-learning
- name: post-cpcode
  property_count: 1
  slug: akamai-post-cpcode
- name: post-tag
  property_count: 1
  slug: akamai-post-tag
- name: post-url
  property_count: 1
  slug: akamai-post-url
- name: pragma-header
  property_count: 4
  slug: akamai-pragma-header
- name: prefetch-request-get-200
  property_count: 4
  slug: akamai-prefetch-request-get-200
- name: prefetch-request-put-200
  property_count: 4
  slug: akamai-prefetch-request-put-200
- name: prefetch-request-put
  property_count: 4
  slug: akamai-prefetch-request-put
- name: problem-details
  property_count: 6
  slug: akamai-problem-details
- name: problem-nested
  property_count: 0
  slug: akamai-problem-nested
- name: problem
  property_count: 6
  slug: akamai-problem
- name: rate-policies
  property_count: 1
  slug: akamai-rate-policies
- name: rate-policy-evaluation-put
  property_count: 1
  slug: akamai-rate-policy-evaluation-put
- name: rate-policy
  property_count: 30
  slug: akamai-rate-policy
- name: reputation-profile
  property_count: 9
  slug: akamai-reputation-profile
- name: reputation-profiles
  property_count: 1
  slug: akamai-reputation-profiles
- name: request-body
  property_count: 1
  slug: akamai-request-body
- name: RequestHeaderCondition
  property_count: 7
  slug: akamai-request-header-condition-2
- name: response
  property_count: 7
  slug: akamai-response
- name: security-controls
  property_count: 7
  slug: akamai-security-controls
- name: Event lines
  property_count: 11
  slug: akamai-siem-event-200
- name: Final metadata line
  property_count: 3
  slug: akamai-siem-response-context
- name: siem-settings
  property_count: 7
  slug: akamai-siem-settings
- name: siem-version
  property_count: 2
  slug: akamai-siem-version
- name: siem-versions
  property_count: 1
  slug: akamai-siem-versions
- name: site-shield-map
  property_count: 16
  slug: akamai-site-shield-map
- name: site-shield-maps
  property_count: 1
  slug: akamai-site-shield-maps
- name: streamed-response-200
  property_count: 0
  slug: akamai-streamed-response-200
- name: TlsFingerprintCondition
  property_count: 3
  slug: akamai-tls-fingerprint-condition
- name: NetworkListCondition
  property_count: 4
  slug: akamai-url-protection-bypass-client-list-condition
- name: RequestHeaderCondition
  property_count: 7
  slug: akamai-url-protection-bypass-request-header-condition
- name: urlProtectionCategory
  property_count: 1
  slug: akamai-url-protection-category
- name: urlProtectionCategory
  property_count: 3
  slug: akamai-url-protection-client-list-category
- name: url-protection-policies
  property_count: 1
  slug: akamai-url-protection-policies
- name: url-protection-policy-hostpath
  property_count: 2
  slug: akamai-url-protection-policy-hostpath
- name: url-protection-policy
  property_count: 18
  slug: akamai-url-protection-policy
- name: validation
  property_count: 5
  slug: akamai-validation
- name: validations
  property_count: 3
  slug: akamai-validations
- name: version-notes-get-200
  property_count: 1
  slug: akamai-version-notes-get-200
- name: version-notes-put-200
  property_count: 1
  slug: akamai-version-notes-put-200
- name: version-notes-put
  property_count: 1
  slug: akamai-version-notes-put
- name: waf-config-version
  property_count: 9
  slug: akamai-waf-config-version
- name: waf-config-versions
  property_count: 11
  slug: akamai-waf-config-versions
- name: attack-payload-logging-get-200
  property_count: 3
  slug: appsec-attack-payload-logging-get-200
- name: attack-payload-logging-put-200
  property_count: 3
  slug: appsec-attack-payload-logging-put-200
- name: attack-payload-logging-put
  property_count: 3
  slug: appsec-attack-payload-logging-put
- name: attack-payload-logging
  property_count: 1
  slug: appsec-attack-payload-logging
- name: NetworkListCondition
  property_count: 4
  slug: appsec-behavioral-ddos-bypass-client-list-condition
- name: RequestHeaderCondition
  property_count: 7
  slug: appsec-behavioral-ddos-bypass-request-header-condition
- name: behavioral-ddos-host-path-exception
  property_count: 2
  slug: appsec-behavioral-ddos-host-path-exception
- name: behavioral-ddos-profile
  property_count: 16
  slug: appsec-behavioral-ddos-profile
- name: behavioral-ddos-profiles
  property_count: 1
  slug: appsec-behavioral-ddos-profiles
- name: behavioral-ddos-sensitivity-override
  property_count: 3
  slug: appsec-behavioral-ddos-sensitivity-override
- name: behavioral-ddos-suspend
  property_count: 3
  slug: appsec-behavioral-ddos-suspend
- name: bypass-network-lists-get
  property_count: 1
  slug: appsec-bypass-network-lists-get
- name: bypass-network-lists-put
  property_count: 1
  slug: appsec-bypass-network-lists-put
- name: ClientReputationCondition
  property_count: 5
  slug: appsec-client-reputation-condition
- name: config-clone-post
  property_count: 2
  slug: appsec-config-clone-post
- name: config-custom-rules-usage-request
  property_count: 1
  slug: appsec-config-custom-rules-usage-request
- name: config-custom-rules-usage-response
  property_count: 1
  slug: appsec-config-custom-rules-usage-response
- name: config-get
  property_count: 7
  slug: appsec-config-get
- name: config-post
  property_count: 8
  slug: appsec-config-post
- name: config-rename
  property_count: 2
  slug: appsec-config-rename
- name: configs-get
  property_count: 1
  slug: appsec-configs-get
- name: cookie-settings
  property_count: 2
  slug: appsec-cookie-settings
- name: custom-denies
  property_count: 1
  slug: appsec-custom-denies
- name: custom-deny
  property_count: 4
  slug: appsec-custom-deny
- name: custom-rule
  property_count: 16
  slug: appsec-custom-rule
- name: post-cpcode
  property_count: 1
  slug: fast-purge-post-cpcode
- name: post-tag
  property_count: 1
  slug: fast-purge-post-tag
- name: post-url
  property_count: 1
  slug: fast-purge-post-url
- name: response
  property_count: 7
  slug: fast-purge-response
- name: problem-nested
  property_count: 0
  slug: siem-problem-nested
- name: problem
  property_count: 6
  slug: siem-problem
- name: Event lines
  property_count: 11
  slug: siem-siem-event-200
- name: Final metadata line
  property_count: 3
  slug: siem-siem-response-context
- name: streamed-response-200
  property_count: 0
  slug: siem-streamed-response-200
- name: http-problem-details-nested
  property_count: 0
  slug: site-shield-http-problem-details-nested
- name: http-problem-details
  property_count: 6
  slug: site-shield-http-problem-details
- name: site-shield-map
  property_count: 16
  slug: site-shield-site-shield-map
- name: site-shield-maps
  property_count: 1
  slug: site-shield-site-shield-maps
json_structures:
- name: Akamai Structure
  property_count: 0
  slug: akamai-structure
jsonld:
- class_count: 3
  name: Akamai Context
  property_count: 23
  slug: akamai-context
layout: provider
mcp_servers:
- description: Akamai publishes one official Model Context Protocol server, akamai-cloud-mcp, covering Akamai Cloud (Linode). It is read-only by construction - a GET-only HTTP client, an allowlist serializer and a r
  name: Akamai Cloud MCP Server
  slug: akamai-cloud-mcp-server
modified: '2026-05-30'
name: Akamai
nav: Providers
network: true
overview: 'Akamai publishes 13 API contracts, indexed on the [APIs.io](https://apis.io/) network as 210 APIs, including DataStream 2 API V2, Identity Cloud Webhooks V3 API, Access tokens API, and 207 more. Tagged areas include CDN, Cloud, Edge Computing, Networks, and Platform.


  The Akamai catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Akamai''s developer surface includes API reference, getting-started guide, signup flow, sandbox, CLI, developer portal, documentation, and 48 more developer resources.'
plans:
- name: Akamai Plans Pricing
  plan_count: 3
  slug: akamai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 2
  name: Akamai Rate Limits
  slug: akamai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Akamai — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: akamai-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Akamai API Rules
  rule_count: 58
  severity_counts:
    error: 41
    hint: 0
    info: 3
    warn: 14
  slug: akamai-rules
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Akamai API Rules
  rule_count: 26
  severity_counts:
    error: 11
    hint: 0
    info: 5
    warn: 10
  slug: akamai-spectral-rules
scopes:
- name: Akamai Scopes
  scope_count: 37
  slug: akamai-scopes
  summary_line: 37 scopes · authorizationCode
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: base
      contribution: -4.76
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 47.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.6
  coverage:
    artifact_dirs: 46
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 31.8
    contract_quality: 60.8
    developer_ergonomics: 66.9
    discoverability: 68.3
    operational_transparency: 38.1
  open_source:
    applies: true
    score: 0.0
  previous_composite: 46.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 144
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/akamai/akamai-2026-06-20T171446.png
security:
- kind: domain-security
  name: Akamai Domain Security
  slug: akamai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Akamai Vulnerability Disclosure
  slug: akamai-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 5
skills:
- name: akamai-create-and-retrieve-resource
  slug: akamai-create-and-retrieve-resource
  url: https://artifacts.apis.io/akamai/skills/akamai-create-and-retrieve-resource.md
- name: akamai-onboarding-activation-status
  slug: akamai-onboarding-activation-status
  url: https://artifacts.apis.io/akamai/skills/akamai-onboarding-activation-status.md
- name: akamai-onboarding-create-and-configure
  slug: akamai-onboarding-create-and-configure
  url: https://artifacts.apis.io/akamai/skills/akamai-onboarding-create-and-configure.md
- name: akamai-register-and-verify-endpoint
  slug: akamai-register-and-verify-endpoint
  url: https://artifacts.apis.io/akamai/skills/akamai-register-and-verify-endpoint.md
- name: akamai-subscription-manage
  slug: akamai-subscription-manage
  url: https://artifacts.apis.io/akamai/skills/akamai-subscription-manage.md
slug: akamai
tags:
- CDN
- Cloud
- Edge Computing
- Networks
- Platform
- Security
- API Discovery
- API Security
- Cloud Security
- Posture Management
- Runtime Protection
- Threat Protection
use_cases:
- description: Broadcasters and OTT platforms deliver live and on-demand video at scale using Akamai Media Services.
  name: Media Streaming
- description: Retailers accelerate page load times and checkout flows with Ion and adaptive acceleration.
  name: E-Commerce Acceleration
- description: Enterprises implement zero trust access for applications using Enterprise Application Access.
  name: Zero Trust Security
- description: Organizations discover and protect APIs from threats using Akamai API Security platform.
  name: API Security
- description: Game publishers distribute updates, reduce latency, and prevent DDoS attacks on gaming platforms.
  name: Gaming
- description: Automotive and device manufacturers deliver secure over-the-air firmware updates via IoT OTA.
  name: IoT Firmware Updates
website: https://www.akamai.com/
---
