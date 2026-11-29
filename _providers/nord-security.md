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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: true
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.0
  scored_at: '2026-11-28'
api_count: 7
apis:
- description: Remote MCP server that lets any MCP-compatible assistant query the NordStellar platform in natural language. Clients connect through the open-source nordstellar-mcp auth proxy (PyPI, run via uvx, or a
  name: NordStellar MCP Server
  slug: nordstellar-mcp-server
- description: Partner-facing API behind the NordLayer Service Management Portal. API keys are self-issued in the SMP Integrations tab with expiry and one-time visibility, and let MSPs create client organizations, r
  name: NordLayer Partner / MSP API
  slug: nordlayer-partner-msp-api
- description: 'SCIM-based user provisioning surface used to create users, update user attributes, deactivate users and push groups from Okta and Microsoft Entra ID into NordLayer. The SCIM secret token is issued in '
  name: NordLayer SCIM 2.0 Provisioning
  slug: nordlayer-scim-20-provisioning
- description: Usage-reporting API for NordPass provider/MSP partners, documented in the NordPass help centre. NordPass separately supports SCIM provisioning from Okta and Microsoft Entra ID for NordPass Business. T
  name: NordPass Provider API
  slug: nordpass-provider-api
- description: 'Unauthenticated JSON API that NordVPN''s own clients and the open-source Linux client use to enumerate the server estate — servers, countries, cities, groups and technologies. It is publicly reachable '
  name: NordVPN Public Server API
  slug: nordvpn-public-server-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for administering API keys, and web hook settings. These operations enable administrators to list and manage API keys, update webhook configuration.
  name: Nord Security API User Management API
  slug: nord-security-api-user-management-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Applications API from Nord Security — 1 operation(s) for applications.
  name: Nord Security Applications API
  slug: nord-security-applications-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The AUC API from Nord Security — 2 operation(s) for auc.
  name: Nord Security AUC API
  slug: nord-security-auc-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for retrieving detailed metadata about breach origins, including databases. These operations provide comprehensive context about database breach incidents, affected platforms, and exposure s
  name: Nord Security Breached Databases API
  slug: nord-security-breached-databases-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Company Details API from Nord Security — 4 operation(s) for company details.
  name: Nord Security Company Details API
  slug: nord-security-company-details-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for comprehensive cookie data monitoring in data breaches, including zero-knowledge search capabilities. These operations enable robust cookie security protection and exposure assessment.
  name: Nord Security Cookie Intelligence API
  slug: nord-security-cookie-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Cookies API from Nord Security — 1 operation(s) for cookies.
  name: Nord Security Cookies API
  slug: nord-security-cookies-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: 'Endpoints for retrieving detailed metadata about breach origins, including credential lists. These operations provide comprehensive context about credential list breach incidents, affected platforms, '
  name: Nord Security Credential Lists API
  slug: nord-security-credential-lists-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for comprehensive credit card data monitoring in data breaches, including zero-knowledge search capabilities. These operations enable robust credit card security protection and exposure asse
  name: Nord Security Credit Card Intelligence API
  slug: nord-security-credit-card-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Crypto Addresses API from Nord Security — 1 operation(s) for crypto addresses.
  name: Nord Security Crypto Addresses API
  slug: nord-security-crypto-addresses-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for searching scraped content from the dark web
  name: Nord Security Dark Web Intelligence API
  slug: nord-security-dark-web-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for investigating domain exposure in data breaches, including detailed breach information and compromise analysis. These operations support protection against domain hijacking, phishing atta
  name: Nord Security Domain Intelligence API
  slug: nord-security-domain-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for comprehensive email address monitoring in data breaches, including detailed breach information, password exposure, and statistical analysis. These operations enable robust email security
  name: Nord Security Email Intelligence API
  slug: nord-security-email-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Events API from Nord Security — 36 operation(s) for events.
  name: Nord Security Events API
  slug: nord-security-events-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Files API from Nord Security — 8 operation(s) for files.
  name: Nord Security Files API
  slug: nord-security-files-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Lists API from Nord Security — 3 operation(s) for lists.
  name: Nord Security Lists API
  slug: nord-security-lists-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for retrieving detailed metadata about breach origins, including malware logs. These operations provide comprehensive context about malware logs breach incidents, affected platforms, and exp
  name: Nord Security Malware Logs Intelligence API
  slug: nord-security-malware-logs-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The ML Models API from Nord Security — 2 operation(s) for ml models.
  name: Nord Security ML Models API
  slug: nord-security-ml-models-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for comprehensive national identification number data monitoring in data breaches, including zero-knowledge search capabilities. These operations enable robust national identification number
  name: Nord Security National Identification Number Intelligence API
  slug: nord-security-national-identification-number-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Partners API from Nord Security — 4 operation(s) for partners.
  name: Nord Security Partners API
  slug: nord-security-partners-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for comprehensive password data monitoring in data breaches, including zero-knowledge search capabilities. These operations enable robust password security protection and exposure assessment
  name: Nord Security Password Intelligence API
  slug: nord-security-password-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for investigating phone number exposure in data breaches, including detailed breach information and compromise analysis. These operations support protection against SIM swapping, phone-based
  name: Nord Security Phone Intelligence API
  slug: nord-security-phone-intelligence-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for generating OSINT-based profiling reports on email addresses and phone numbers. Reports aggregate data from external intelligence sources, enrich it with internal breach data, and produce
  name: Nord Security Profiling API
  slug: nord-security-profiling-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Projects API from Nord Security — 6 operation(s) for projects.
  name: Nord Security Projects API
  slug: nord-security-projects-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Results API from Nord Security — 8 operation(s) for results.
  name: Nord Security Results API
  slug: nord-security-results-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Scanning API from Nord Security — 2 operation(s) for scanning.
  name: Nord Security Scanning API
  slug: nord-security-scanning-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Endpoints for managing user subscriptions to data breach monitoring services. These operations enable administrators to create, update, and delete subscriptions for email addresses, phone numbers, dom
  name: Nord Security Subscription Management API
  slug: nord-security-subscription-management-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The URL scanner API from Nord Security — 1 operation(s) for url scanner.
  name: Nord Security URL scanner API
  slug: nord-security-url-scanner-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: The Urls API from Nord Security — 4 operation(s) for urls.
  name: Nord Security URLS API
  slug: nord-security-urls-api
- baseURL: https://enterprise-data-api.nordstellar.com
  baseurl_source: declared
  description: Utility endpoints for supporting zero-knowledge functionalities, such as retrieving salts. These operations are essential for the proper functioning of zero-knowledge security features.
  name: Nord Security Utility Endpoints API
  slug: nord-security-utility-endpoints-api
artifact_total: 68
collections:
- collection_type: open
  name: Company Risk Scoring API
  slug: open-nord-security-nordstellar-company-risk-scoring-api
- collection_type: open
  name: Cybersec API
  slug: open-nord-security-nordstellar-cybersec-api
- collection_type: open
  name: NordStellar Enterprise Data API
  slug: open-nord-security-nordstellar-enterprise-data-api
- collection_type: open
  name: Nordstellar Partners API
  slug: open-nord-security-nordstellar-partners-api
- collection_type: open
  name: Platform Integration API
  slug: open-nord-security-nordstellar-platform-integration-api-v1
- collection_type: open
  name: Platform Integration API
  slug: open-nord-security-nordstellar-platform-integration-api-v2
- collection_type: open
  name: Platform Integration API
  slug: open-nord-security-nordstellar-platform-integration-api-v3
common:
- group: commercial
  href: https://artifacts.apis.io/nord-security/plans/nord-security-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nord-security-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://nordsecurity.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://nordsecurity.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/nord-security/capabilities/nord-security-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/nord-security-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/nord-security/overlays/nord-security-nordstellar-enterprise-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nord-security-nordstellar-enterprise-data-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/nord-security/overlays/nord-security-nordstellar-platform-integration-api-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/nord-security-nordstellar-platform-integration-api-v3-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/NordStellar/nordstellar-mcp/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/NordStellar/nordstellar-mcp/releases
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/NordStellar/nordstellar-mcp/blob/main/SECURITY.md
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/NordStellar/nordstellar-mcp/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/NordStellar/nordstellar-mcp/blob/main/CONTRIBUTING.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/NordStellar/nordstellar-mcp/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://nordsecurity.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.nordstellar.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nordstellar.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nordstellar.com/enterprise-apis/product-integrations/swagger
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nordstellar.com/quick-start
- group: operate
  title: ''
  type: Support
  url: https://nordsecurity.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.nordlayer.com/docs/
- group: company
  title: ''
  type: Blog
  url: https://nordsecurity.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NordSecurity
- group: commercial
  title: ''
  type: Pricing
  url: https://nordstellar.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://platform.nordstellar.com/login
- group: start
  title: ''
  type: Login
  url: https://platform.nordstellar.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://business.nordsec.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nordsecurity.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nordvpn.com/
- group: auth
  title: ''
  type: Compliance
  url: https://nordlayer.com/compliance/
- group: auth
  title: ''
  type: Security
  url: https://nordlayer.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/nord-security/well-known/nord-security-nordlayer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nord-security-nordlayer-security.txt
- group: agent
  href: https://artifacts.apis.io/nord-security/well-known/nord-security-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nord-security-well-known.yml
- group: auth
  href: https://artifacts.apis.io/nord-security/security/nord-security-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nord-security-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nord-security/security/nord-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nord-security-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nord-security/security/nord-security-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/nord-security-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/nord-security/authentication/nord-security-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nord-security-authentication.yml
- group: design
  href: https://artifacts.apis.io/nord-security/conventions/nord-security-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nord-security-conventions.yml
- group: design
  href: https://artifacts.apis.io/nord-security/conformance/nord-security-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nord-security-conformance.yml
- group: design
  href: https://artifacts.apis.io/nord-security/errors/nord-security-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nord-security-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nord-security/data-model/nord-security-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nord-security-data-model.yml
- group: design
  href: https://artifacts.apis.io/nord-security/lifecycle/nord-security-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nord-security-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/nord-security/changelog/nord-security-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/nord-security-changelog.yml
- group: operate
  href: https://artifacts.apis.io/nord-security/rate-limits/nord-security-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nord-security-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/nord-security/packages/nord-security-packages.yml
  title: ''
  type: Packages
  url: packages/nord-security-packages.yml
- group: build
  href: https://artifacts.apis.io/nord-security/packages/nord-security-packages.yml
  title: ''
  type: SDKs
  url: packages/nord-security-packages.yml
- group: agent
  href: https://artifacts.apis.io/nord-security/mcp/nord-security-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nord-security-mcp.yml
- group: build
  href: https://artifacts.apis.io/nord-security/mcp/nord-security-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/nord-security-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nord-security/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/nord-security/llms/nord-security-nordvpn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nord-security-nordvpn-llms.txt
- group: agent
  href: https://artifacts.apis.io/nord-security/llms/nord-security-nordlayer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nord-security-nordlayer-llms.txt
- group: other
  href: https://artifacts.apis.io/nord-security/grpc/nord-security-nordvpn-daemon-service.proto
  title: ''
  type: Protobuf
  url: grpc/nord-security-nordvpn-daemon-service.proto
- group: other
  href: https://artifacts.apis.io/nord-security/grpc/nord-security-nordvpn-meshnet-service.proto
  title: ''
  type: Protobuf
  url: grpc/nord-security-nordvpn-meshnet-service.proto
- group: other
  href: https://artifacts.apis.io/nord-security/grpc/nord-security-nordvpn-fileshare-service.proto
  title: ''
  type: Protobuf
  url: grpc/nord-security-nordvpn-fileshare-service.proto
- group: other
  href: https://artifacts.apis.io/nord-security/grpc/nord-security-nordvpn-norduser-service.proto
  title: ''
  type: Protobuf
  url: grpc/nord-security-nordvpn-norduser-service.proto
- group: other
  href: https://artifacts.apis.io/nord-security/grpc/nord-security-nordvpn-daemon-telemetry-v1-service.proto
  title: ''
  type: Protobuf
  url: grpc/nord-security-nordvpn-daemon-telemetry-v1-service.proto
- group: other
  href: https://artifacts.apis.io/nord-security/grpc/nord-security-llt-ens.proto
  title: ''
  type: Protobuf
  url: grpc/nord-security-llt-ens.proto
- group: commercial
  href: https://artifacts.apis.io/nord-security/terms/nord-security-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nord-security-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nord-security/compliance/nord-security-compliance.yml
  title: ''
  type: Attestations
  url: compliance/nord-security-compliance.yml
- group: other
  href: https://artifacts.apis.io/nord-security/eligibility/nord-security-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nord-security-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nord-security/ai-preferences/nord-security-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nord-security-ai-preferences.yml
created: '2026-08-01'
description: Nord Security is a Lithuania-founded digital security and privacy company whose consumer and business portfolio spans NordVPN, NordPass, NordLocker, NordLayer (network access security for business), NordProtect/Coveron, Saily (eSIM) and NordStellar (external threat exposure management). Its developer-facing surface is concentrated in NordStellar, which publishes five OpenAPI-described enterprise APIs — the Enterprise Data (Dark Web) API, Company Risk Scoring API, Cybersec API, Partners API and Platform Integrations API — plus a remote MCP server, sixteen provider-published agent skills, an n8n community node and SIEM integrations (Microsoft Sentinel, CrowdStrike). NordLayer adds SCIM 2.0 user provisioning and a partner/MSP API key surface, while the NordSecurity GitHub organization publishes the NordVPN Linux client together with 43 gRPC/protobuf service definitions covering the daemon, meshnet, fileshare, norduser and telemetry surfaces.
finops:
- has_sources: true
  method: derived
  name: Nord Security Finops
  primary_unit: monitored assets
  service_category: ''
  slug: nord-security-finops
  template: false
image: https://res.cloudinary.com/nordsec/image/upload/q_auto,f_auto/v1/nord-security-web/global/meta/social-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at platform-mcp.nordstellar.com over HTTP; 4 tools listed.
  name: Nord Security MCP Server
  slug: nordstellar
modified: '2026-10-06'
name: Nord Security
nav: Providers
network: true
overview: 'Nord Security publishes 7 API contracts, indexed on the [APIs.io](https://apis.io/) network as 35 APIs, including API User Management API, Applications API, AUC API, and 32 more. Tagged areas include Cybersecurity, Threat Intelligence, Dark Web Monitoring, Attack Surface Management, and Breach Intelligence.


  The Nord Security catalog on APIs.io includes 1 Spectral governance ruleset.


  Nord Security''s developer surface includes engineering blog, documentation, API reference, getting-started guide, support, pricing, signup flow, and 52 more developer resources.'
plans:
- name: Nord Security Plans Pricing
  plan_count: 3
  slug: nord-security-plans-pricing
- name: Nord Security Price Estimates
  plan_count: 0
  slug: nord-security-price-estimates
random_paper: 16
rate_limits:
- limit_count: 0
  name: Nord Security Rate Limits
  slug: nord-security-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Nord Security API Rules
  rule_count: 53
  severity_counts:
    error: 29
    hint: 0
    info: 5
    warn: 19
  slug: nord-security-rules
score:
  band: exemplar
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.03
      facet: regulatory
      mean: 15.1
      score: 35.3
      weight: 0.15
    - against: base
      contribution: 3.98
      facet: open_source
      score: 100.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.53
  coverage:
    artifact_dirs: 38
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 58.1
    developer_ergonomics: 71.4
    discoverability: 80.0
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  open_source:
    applies: true
    score: 100.0
  previous_composite: 66.5
  provenance:
    conformance: derived
    contracts:
      callable: 10.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/nord-security/nord-security-2026-08-07T185512.png
security:
- kind: authentication
  name: Nord Security Authentication
  slug: nord-security-authentication
  summary_line: apiKey/http · 6 schemes
- kind: domain-security
  name: Nord Security Domain Security
  slug: nord-security-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Nord Security Vulnerability Disclosure
  slug: nord-security-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Nord Security Trust Center
  slug: nord-security-trust-center
  summary_line: ISO 27001, SOC 2 Type II, HIPAA, PCI DSS
skill_count: 16
skills:
- name: asset-dark-web-research
  slug: nord-security-asset-dark-web-research
- name: attack-surface-management
  slug: nord-security-attack-surface-management
- name: cis-controls-audit
  slug: nord-security-cis-controls-audit
- name: company-compliance-review
  slug: nord-security-company-compliance-review
- name: dark-web-search
  slug: nord-security-dark-web-search
- name: data-center-compliance-review
  slug: nord-security-data-center-compliance-review
- name: domain-squatting
  slug: nord-security-domain-squatting
- name: externally-exposed-network-overview
  slug: nord-security-externally-exposed-network-overview
- name: iso-27001-audit
  slug: nord-security-iso-27001-audit
- name: malware-infection-analysis
  slug: nord-security-malware-infection-analysis
- name: nist-800-53-audit
  slug: nord-security-nist-800-53-audit
- name: nist-csf-audit
  slug: nord-security-nist-csf-audit
- name: nordstellar
  slug: nord-security-nordstellar-general
- name: pci-dss-audit
  slug: nord-security-pci-dss-audit
- name: soc-2-audit
  slug: nord-security-soc-2-audit
- name: web-application-review
  slug: nord-security-web-application-review
slug: nord-security
tags:
- Cybersecurity
- Threat Intelligence
- Dark Web Monitoring
- Attack Surface Management
- Breach Intelligence
- VPN
- Password Management
- Network Security
- Zero Trust
- Privacy
- MCP
- Agent Skills
- gRPC
- Company
website: https://nordsecurity.com/
---
