---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Ease Agentic Access
  operation_count: 8
  slug: ease-agentic-access
  summary_line: 8 operations
api_count: 2
apis:
- description: 'The public WordPress REST API (wp-json) of the Ease website at www.ease.com: the route index of the site''s content management system, catalogued as one site surface rather than as separate APIs.'
  name: Ease Website (WordPress REST)
  slug: ease-com-website-wordpress-rest
- baseURL: https://status.ease.com/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Unresolved and historical incidents, each composed of dated incident updates.
  name: Ease Incidents API
  slug: ease-incidents-api
- baseURL: https://status.ease.com/api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Upcoming, active and historical scheduled maintenance windows.
  name: Ease Maintenance API
  slug: ease-maintenance-api
- baseURL: https://status.ease.com/api/v2
  baseurl_source: declared
  conformant_ops: 3
  description: Rollup status indicator and per-component status for the Ease platform.
  name: Ease Status API
  slug: ease-status-api
artifact_total: 20
asyncapis:
- description: ''
  name: Ease Status Webhooks
  slug: ease-status-webhooks
collections:
- collection_type: open
  name: API Collection
  slug: open-ease-content-wp-routes-original
- collection_type: open
  name: Ease Status API
  slug: open-ease-status
common:
- group: other
  href: https://artifacts.apis.io/ease/overlays/ease-status-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ease-status-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ease/mcp/ease-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ease-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ease/agentic-access/ease-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ease-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ease/authentication/ease-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ease-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ease/security/ease-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ease-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ease/conventions/ease-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ease-conventions.yml
- group: design
  href: https://artifacts.apis.io/ease/errors/ease-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ease-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ease/lifecycle/ease-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ease-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.employeenavigator.com/ease-platform-sunset-announcement/
- group: design
  href: https://artifacts.apis.io/ease/conformance/ease-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ease-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.ease.com/product/security/sso/
- group: auth
  href: https://artifacts.apis.io/ease/security/ease-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ease-trust-center.yml
- group: design
  href: https://artifacts.apis.io/ease/data-model/ease-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ease-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ease/well-known/ease-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ease-well-known.yml
- group: design
  href: https://artifacts.apis.io/ease/asyncapi/ease-status-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ease-status-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ease/llms/ease-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ease-llms.txt
- group: agent
  href: https://artifacts.apis.io/ease/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/ease/examples/ease-partners.json
  title: ''
  type: Examples
  url: examples/ease-partners.json
- group: docs
  title: ''
  type: APIReference
  url: https://status.ease.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://help.ease.com/
- group: start
  title: ''
  type: Login
  url: https://secure.ease.com/
- group: company
  title: ''
  type: Website
  url: https://www.ease.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ease.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ease.com/blog/feed/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ease
- group: operate
  title: ''
  type: Support
  url: https://www.ease.com/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.ease.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ease.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ease.com/pricing/
- group: auth
  title: ''
  type: Security
  url: https://www.ease.com/product/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ease.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ease.com/terms/
- group: company
  title: ''
  type: PartnerProgram
  url: https://www.ease.com/partners/join-us/
- group: other
  title: ''
  type: Marketplace
  url: https://www.ease.com/marketplace/
- group: commercial
  href: https://artifacts.apis.io/ease/terms/ease-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ease-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ease/privacy/ease-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ease-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ease/compliance/ease-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ease-compliance.yml
- group: other
  href: https://artifacts.apis.io/ease/eligibility/ease-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ease-eligibility.yml
created: '2026-07-25'
description: 'Ease (legally Enrollease, Inc., San Francisco, with offices in Las Vegas and Omaha) is a United States benefits administration and HR platform sold through insurance brokers to small and mid-sized employers of roughly 2-250 employees. It covers online benefits enrollment, benefits and plan management, ACA reporting, onboarding and offboarding, and a partner marketplace spanning carriers, general agencies, third-party administrators, payroll providers and agency management systems. Ease is a group-benefits distribution platform rather than a risk carrier, so its lines of business are medical, dental, vision, life, AD&D, STD, LTD and voluntary/supplemental products written by its carrier partners. It was acquired by Employee Navigator in April 2023 and is now in announced end-of-life: Employee Navigator published a dated two-phase sunset on 2026-06-03 under which no new companies can be added to Ease from 2027-01-01 and the platform goes read-only, with integrations and support
  discontinued, on 2027-07-01. Its benefits API posture is partner-gated and closed: Ease publishes no public developer portal and no API reference for the product. developer.ease.com, developers.ease.com, api.ease.com and docs.ease.com all resolve through wildcard DNS to the Ease application sign-in page, and ease.com/developers, /api, /developer and /integrations return 404. The real integration surface is EaseConnect (self-service mapping of ANSI X12 EDI 834 enrollment files to carriers), EaseConnect+ (privately negotiated direct carrier data connections, which in the Principal integration include an Evidence of Insurability API and a Member Benefits API that Ease never documents publicly), marketplace API integrations with payroll and HRIS vendors such as ADP Workforce Now, ADP RUN, BambooHR, Paycor and Paylocity, and a partner portal whose data leaves by scheduled report or SFTP. Ease does however operate two real, anonymous, machine-readable read surfaces that this record captures:
  the WordPress REST API behind www.ease.com, which serves the full Ease Marketplace partner directory (110 partners, 16 partner types, 23 benefit types) alongside blog, page, event and testimonial content; and the Atlassian Statuspage v2 API on status.ease.com, which serves platform status, component health, incident history and an anonymous incident-webhook subscription. No ACORD, AL3, NGDS or IVANS reference appears anywhere on the site - Ease operates in the group-benefits ANSI X12 834 idiom, not the P&C ACORD idiom.'
examples:
- key_count: 17
  name: Ease Content Types
  slug: ease-content-types
- key_count: 2
  name: Ease Status Components
  slug: ease-status-components
- key_count: 2
  name: Ease Status Incidents
  slug: ease-status-incidents
- key_count: 2
  name: Ease Status Status
  slug: ease-status-status
- key_count: 5
  name: Ease Status Summary
  slug: ease-status-summary
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Ease
nav: Providers
network: true
overview: 'Ease publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Incidents API, Maintenance API, Status API, and 1 more. Tagged areas include Insurance, United States, Employee Benefits, Benefits Administration, and Group Benefits.


  The Ease catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ease''s developer surface includes authentication, code examples, API reference, documentation, engineering blog, support, pricing, and 31 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Ease API Rules
  rule_count: 69
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 4
  slug: ease-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 16.6
      score: 28.0
      weight: 0.15
    base: 40.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.57
  coverage:
    artifact_dirs: 32
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 31.8
    contract_quality: 25.2
    developer_ergonomics: 36.6
    discoverability: 57.1
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 42.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/ease/ease-2026-07-25T212704.png
security:
- kind: authentication
  name: Ease Authentication
  slug: ease-authentication
  summary_line: none/http · 2 schemes
- kind: domain-security
  name: Ease Domain Security
  slug: ease-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Ease Trust Center
  slug: ease-trust-center
  summary_line: SOC 2 Type II, HITRUST, HIPAA, GDPR, CCPA, 23 NYCRR 500 (NYDFS), NIST
skill_count: 3
skills:
- name: Research Ease content and events
  slug: ease-content-research
  url: https://artifacts.apis.io/ease/skills/ease-content-research.md
- name: Discover Ease Marketplace partners
  slug: ease-marketplace-partner-discovery
  url: https://artifacts.apis.io/ease/skills/ease-marketplace-partner-discovery.md
- name: Monitor Ease platform status
  slug: ease-platform-status-monitoring
  url: https://artifacts.apis.io/ease/skills/ease-platform-status-monitoring.md
slug: ease
tags:
- Insurance
- United States
- Employee Benefits
- Benefits Administration
- Group Benefits
- Health Insurance
- Insurtech
- Brokerage
- Enrollment
- EDI
- Payroll
- Human Resources
- Marketplace
- Status
website: https://www.ease.com/
---
