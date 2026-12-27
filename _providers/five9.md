---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API used by agent and supervisor applications to log in, manage state, handle interactions, and access supervisor monitoring features on the Five9 cloud contact center platform. Authenticated via
  name: Five9 Agent and Supervisor REST API
  slug: agent-supervisor-rest-api
- description: SOAP-based Web Services API for configuring and administering the Five9 contact center, including campaigns, skills, users, dispositions, lists, and dialer settings.
  name: Five9 Configuration Web Services
  slug: configuration-web-services
- description: SOAP-based Statistics (Supervisor) Web Services API for retrieving real-time contact center statistics and supervisor data from Five9 (WsSupervisorService, namespace http://service.supervisor.ws.five9
  name: Five9 Statistics Web Services
  slug: statistics-web-services
- baseURL: https://api.prod.us.five9.net
  baseurl_source: declared
  description: REST API for creating chats and sending customer messages, attachments, typing indicators and delivery acknowledgements into Five9 from a custom messaging channel (messaging-service/v1), with outbound
  name: Five9 Open Messaging API
  slug: open-messaging-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/five9/plans/five9-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/five9-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/five9/components/five9-components.yml
  title: ''
  type: Components
  url: components/five9-components.yml
- group: operate
  href: https://artifacts.apis.io/five9/changelog/five9-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/five9-changelog.yml
- group: design
  href: https://artifacts.apis.io/five9/conventions/five9-conventions.yml
  title: ''
  type: Conventions
  url: conventions/five9-conventions.yml
- group: start
  href: https://artifacts.apis.io/five9/sandbox/five9-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/five9-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://www.five9.com/trust/vdp
- group: auth
  href: https://artifacts.apis.io/five9/authentication/five9-authentication.yml
  title: ''
  type: Authentication
  url: authentication/five9-authentication.yml
- group: design
  href: https://artifacts.apis.io/five9/lifecycle/five9-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/five9-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/five9/conformance/five9-conformance.yml
  title: ''
  type: Conformance
  url: conformance/five9-conformance.yml
- group: auth
  href: https://artifacts.apis.io/five9/well-known/five9-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/five9-security.txt
- group: agent
  href: https://artifacts.apis.io/five9/well-known/five9-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/five9-well-known.yml
- group: other
  href: https://artifacts.apis.io/five9/hosts/five9-hosts.yml
  title: ''
  type: Hosts
  url: hosts/five9-hosts.yml
- group: build
  href: https://artifacts.apis.io/five9/integrations/five9-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/five9-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/five9/vendors/five9-vendors.yml
  title: ''
  type: Vendors
  url: vendors/five9-vendors.yml
- group: build
  href: https://artifacts.apis.io/five9/packages/five9-packages.yml
  title: ''
  type: SDKs
  url: packages/five9-packages.yml
- group: build
  href: https://artifacts.apis.io/five9/packages/five9-packages.yml
  title: ''
  type: Packages
  url: packages/five9-packages.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.five9.com/rss.xml
- group: auth
  href: https://artifacts.apis.io/five9/security/five9-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/five9-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/five9/security/five9-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/five9-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/five9
- group: company
  title: ''
  type: Website
  url: https://www.five9.com
- group: docs
  title: ''
  type: Documentation
  url: https://documentation.five9.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.five9.com/development
- group: commercial
  title: ''
  type: Pricing
  url: https://www.five9.com/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Five9DeveloperProgram
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Five9DeveloperProgram
- group: operate
  title: ''
  type: Support
  url: https://www.five9.com/support
- group: operate
  title: ''
  type: Community
  url: https://community.five9.com/s/?language=en_US
- group: company
  title: ''
  type: Blog
  url: https://www.five9.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.five9.com/company/newsroom
- group: other
  title: ''
  type: APIOverview
  url: https://www.five9.com/platform/integrations-and-ecosystem/apis-and-sdks
- group: start
  title: ''
  type: Login
  url: https://login.five9.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.five9.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.five9.com/platform/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.five9.com/legal/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.five9.com/legal/privacypolicy
- group: operate
  title: ''
  type: Contact
  url: https://www.five9.com/about/contact
coverage:
  checked: '2026-11-11'
  detail: Five9's Open Messaging OpenAPI YAML on documentation-be.five9.com returns 404 to an anonymous request and its reference bundle on documentation.five9.com redirects to /auth/login; live WSDLs on api.five9.com return 403 without API-user credentials, so only the GitHub-published WSDLs and Postman collection are public.
  evidence:
  - status: 404
    url: https://documentation-be.five9.com/bundle/open-messaging-api/page/open-messaging-api.yaml
  - status: 403
    url: https://api.five9.com/wsadmin/v13/AdminWebService?wsdl
  - status: 403
    url: https://api.five9.com/wssupervisor/v13/SupervisorWebService?wsdl
  reason: customer-only-docs
  state: gated
created: '2026-05-11'
description: Five9 is a leading cloud contact center (CCaaS) platform providing inbound, outbound, blended, and omnichannel customer engagement with intelligent virtual agents, workforce optimization, agent assist, and analytics. Five9 exposes multiple developer APIs including REST APIs for configuration and reporting, SOAP-based Configuration and Statistics Web Services, the Agent and Supervisor REST APIs (app.five9.com/appsvcs), and Voicestream/event APIs, with authentication via session login and API user credentials.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/five9.png
layout: provider
modified: '2026-11-11'
name: Five9
nav: Providers
network: true
overview: 'Five9 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Open Messaging API, and 3 more. Tagged areas include Contact Center, CCaaS, Cloud Telephony, Customer Engagement, and Omnichannel.


  Five9''s developer surface includes changelog, sandbox, authentication, documentation, pricing, GitHub presence, support, and 30 more developer resources.'
plans:
- name: Five9 Plans Pricing
  plan_count: 4
  slug: five9-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Five9 Rate Limits
  slug: five9-rate-limits
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 47.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.53
  coverage:
    artifact_dirs: 23
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 55.3
    discoverability: 78.6
    operational_transparency: 42.9
  previous_composite: 50.5
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/five9/five9-2026-06-20T181255.png
security:
- kind: authentication
  name: Five9 Authentication
  slug: five9-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Five9 Domain Security
  slug: five9-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Five9 Vulnerability Disclosure
  slug: five9-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: five9
tags:
- Contact Center
- CCaaS
- Cloud Telephony
- Customer Engagement
- Omnichannel
- Workforce Optimization
- Virtual Agents
- Agent Assist
website: https://www.five9.com
---
