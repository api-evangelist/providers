---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.0
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ubiquiti Agentic Access
  operation_count: 9
  slug: ubiquiti-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- description: 'The UniFi Network Controller API is the local HTTP API exposed by every UniFi Network controller (UDM, UDM Pro, UDR, Cloud Key, self-hosted controller, UniFi OS consoles). Endpoints are prefixed with '
  name: UniFi Network Controller API
  slug: unifi-network-controller-api
- description: The UISP Network (NMS) API is the per-instance REST API for the network-management half of UISP — Ubiquiti's purpose-built ISP platform for wireless and fiber service providers. Endpoints are served f
  name: UISP Network (NMS) API
  slug: uisp-nms-api
- description: The UISP CRM API is the per-instance REST API for the customer-relationship-management half of UISP, covering clients, services (subscriptions), invoices, payments, quotes, tickets, jobs, taxes, and p
  name: UISP CRM API
  slug: uisp-crm-api
- baseURL: https://api.ui.com/v1
  baseurl_source: declared
  description: UniFi devices managed by the account's hosts
  name: Ubiquiti Devices API
  phrasing_intents:
  - id: listDevices
    intent: List UniFi devices
    question: Which UniFi devices are managed by my hosts?
  phrasing_ops: 1
  slug: ubiquiti-devices-api
- baseURL: https://api.ui.com/v1
  baseurl_source: declared
  description: UniFi OS consoles linked to the UI account
  name: Ubiquiti Hosts API
  phrasing_intents:
  - id: listHosts
    intent: List UniFi OS consoles
    question: Which UniFi OS consoles are in my account?
  - id: getHostById
    intent: Get a UniFi OS console
    question: What is the status of one UniFi OS console?
  phrasing_ops: 2
  slug: ubiquiti-hosts-api
- baseURL: https://api.ui.com/v1
  baseurl_source: declared
  description: WAN performance metrics (latency, packet loss, uptime, bandwidth)
  name: Ubiquiti ISP Metrics API
  phrasing_intents:
  - id: getIspMetrics
    intent: Get ISP performance metrics
    question: How has my ISP performed over the last 24 hours?
  - id: queryIspMetrics
    intent: Query ISP metrics for specific sites
    question: Can I see ISP metrics for just a few sites instead of all of them?
  phrasing_ops: 2
  slug: ubiquiti-isp-metrics-api
- baseURL: https://api.ui.com/v1
  baseurl_source: declared
  description: SD-WAN configurations and deployment status
  name: Ubiquiti SD-WAN API
  phrasing_intents:
  - id: listSdwanConfigs
    intent: List SD-WAN configurations
    question: Which SD-WAN configurations exist in my account?
  - id: getSdwanConfigById
    intent: Get an SD-WAN configuration
    question: How do I view the details of one SD-WAN configuration?
  - id: getSdwanConfigStatus
    intent: Check an SD-WAN configuration's status
    question: Has my SD-WAN configuration been deployed yet?
  phrasing_ops: 3
  slug: ubiquiti-sd-wan-api
- baseURL: https://api.ui.com/v1
  baseurl_source: declared
  description: UniFi Network application sites
  name: Ubiquiti Sites API
  phrasing_intents:
  - id: listSites
    intent: List UniFi Network sites
    question: Which UniFi Network sites belong to my account?
  phrasing_ops: 1
  slug: ubiquiti-sites-api
artifact_total: 33
collections:
- collection_type: open
  name: UniFi Site Manager Devices API
  slug: open-ubiquiti-devices-api
- collection_type: open
  name: UniFi Site Manager Devices Hosts API
  slug: open-ubiquiti-hosts-api
- collection_type: open
  name: UniFi Site Manager Devices ISP Metrics API
  slug: open-ubiquiti-isp-metrics-api
- collection_type: open
  name: UniFi Site Manager Devices SD-WAN API
  slug: open-ubiquiti-sd-wan-api
- collection_type: open
  name: UniFi Site Manager Devices Sites API
  slug: open-ubiquiti-sites-api
- collection_type: open
  name: UniFi Site Manager API
  slug: open-ubiquiti-unifi-site-manager-api
common:
- group: other
  href: https://artifacts.apis.io/ubiquiti/capabilities/ubiquiti-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/ubiquiti-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.ui.com/
- group: agent
  href: https://artifacts.apis.io/ubiquiti/agentic-access/ubiquiti-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ubiquiti-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ubiquiti/security/ubiquiti-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ubiquiti-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ubiquiti/security/ubiquiti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ubiquiti-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ubiquiti/authentication/ubiquiti-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ubiquiti-authentication.yml
- group: start
  title: ''
  type: Portal
  url: https://www.ui.com
- group: start
  title: ''
  type: Portal
  url: https://developer.ui.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ui.com/site-manager-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.ui.com/hc/en-us/articles/30076656117655-Getting-Started-with-the-Official-UniFi-API
- group: docs
  title: ''
  type: Documentation
  url: https://ubntwiki.com/products/software/unifi-controller/api
- group: docs
  title: ''
  type: Documentation
  url: https://help.uisp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://unmscrm.docs.apiary.io/
- group: start
  title: ''
  type: Portal
  url: https://amplifi.com
- group: start
  title: ''
  type: Signup
  url: https://account.ui.com
- group: auth
  title: ''
  type: Authentication
  url: https://unifi.ui.com/settings/api-keys
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.ui.com/site-manager-api/
- group: design
  title: ''
  type: Versioning
  url: https://developer.ui.com/site-manager-api/versioncontrol
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ui.com
- group: company
  title: ''
  type: Blog
  url: https://www.ui.com/blog
- group: operate
  title: ''
  type: Forums
  url: https://community.ui.com
- group: operate
  title: ''
  type: Support
  url: https://help.ui.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ui.com/legal/termsofservice/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ui.com/legal/privacypolicy/
- group: company
  title: ''
  type: Investors
  url: https://ir.ui.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ubiquiti
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ubiquiti-community
- group: build
  title: ''
  type: SDKs
  url: https://github.com/Art-of-WiFi/UniFi-API-client
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ubiquiti-community/go-unifi
- group: build
  title: ''
  type: SDKs
  url: https://github.com/ubiquiti-community/py-unifi
- group: build
  title: ''
  type: SDKs
  url: https://github.com/DiegoMax/uisp
- group: build
  title: ''
  type: Tools
  url: https://github.com/ubiquiti-community/terraform-provider-unifi
- group: build
  title: ''
  type: Tools
  url: https://github.com/ubiquiti-community/external-dns-unifi-webhook
- group: commercial
  href: https://artifacts.apis.io/ubiquiti/plans/ubiquiti-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ubiquiti-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ubiquiti/rate-limits/ubiquiti-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ubiquiti-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ubiquiti/terms/ubiquiti-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ubiquiti-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ubiquiti/privacy/ubiquiti-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ubiquiti-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ubiquiti/eligibility/ubiquiti-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ubiquiti-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ubiquiti/ai-preferences/ubiquiti-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ubiquiti-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ubiquiti/data-license/ubiquiti-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ubiquiti-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: 'Ubiquiti Inc. (NYSE: UI) is an American networking technology company that designs and sells wireless and wired network products for enterprises, service providers, and consumers under the UniFi, UISP, AmpliFi, airMAX, airFiber, and EdgeMax brands. UniFi is a full-stack platform spanning WiFi, switching, routing, identity, surveillance (Protect), access control (Access), and VoIP (Talk), managed locally by the UniFi Network Controller and globally via the UniFi Site Manager cloud at unifi.ui.com. UISP is Ubiquiti''s ISP platform combining a Network Management System (NMS) and a Customer Relationship Management (CRM) module for wireless and fiber service providers. The official UniFi Site Manager API exposes hosts, sites, devices, ISP metrics, and SD-WAN configurations at api.ui.com/v1 with X-API-KEY authentication; UISP NMS and CRM APIs are hosted on each customer instance under /nms/api/v2.1/ and /crm/api/v1.0/ respectively.'
features:
- UniFi — full-stack networking with WiFi access points (UniFi 7), switches, routers (Dream Machine, Dream Router, Dream Wall), VPN, identity, protect cameras, access control, and talk VoIP
- UniFi Site Manager — cloud-based multi-site management at unifi.ui.com with an official REST API at api.ui.com/v1
- UniFi Network Controller — on-premises controller (UDM/UDR/Cloud Key/self-host) with a local REST API used by mobile apps and the web console
- UISP — purpose-built management platform for wireless ISPs and fiber operators, combining NMS (devices, sites, outages) and CRM (clients, invoices, payments)
- AmpliFi — consumer mesh WiFi line with Teleport VPN; managed via mobile app (no public API)
- airMAX / airFiber / GigaBeam / LTU — point-to-point and point-to-multipoint outdoor radios for ISPs
- UniFi Protect — camera and NVR ecosystem with motion analytics and AI detection
- UniFi Access — door access control with NFC, mobile credentials, and visitor management
- UniFi Talk — cloud-hosted VoIP for SMB
- WiFiman speed-test and discovery tools, plus the WiFiman developer SDK
- Official Postman / curl quickstarts and rate-limit headers on the Site Manager API
- Read-only API keys at GA; write scope (adopt, configure) rolling out through 2026
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ubiquiti.png
layout: provider
modified: '2026-05-25'
name: Ubiquiti
nav: Providers
network: true
overview: 'Ubiquiti publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Devices API, Hosts API, ISP Metrics API, and 5 more. Tagged areas include Networking, Wi-Fi, Switching, Routing, and Surveillance.


  The Ubiquiti catalog on APIs.io includes 1 Spectral governance ruleset.


  Ubiquiti''s developer surface includes authentication, developer portal, documentation, getting-started guide, signup flow, engineering blog, support, and 33 more developer resources.'
plans:
- name: Ubiquiti Plans Pricing
  plan_count: 3
  slug: ubiquiti-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 5
  name: Ubiquiti Rate Limits
  slug: ubiquiti-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Ubiquiti API Rules
  rule_count: 69
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 1
  slug: ubiquiti-rules
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 47.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.45
  coverage:
    artifact_dirs: 25
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 48.9
    contract_governance: 13.6
    contract_quality: 56.1
    developer_ergonomics: 51.2
    discoverability: 57.1
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ubiquiti/ubiquiti-2026-06-20T195930.png
security:
- kind: authentication
  name: Ubiquiti Authentication
  slug: ubiquiti-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ubiquiti Domain Security
  slug: ubiquiti-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ubiquiti Vulnerability Disclosure
  slug: ubiquiti-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ubiquiti
tags:
- Networking
- Wi-Fi
- Switching
- Routing
- Surveillance
- Access Control
- ISP
- WISP
- UniFi
- UISP
- Ampli FI
website: https://www.ui.com/
---
