---
access_model:
  confidence: medium
  gated: partner
  gated_source:
  - x-api-posture
  label: Open access
  onboarding: open
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The production OpenID Connect / OAuth 2.0 authorization server for the AssistPoint platform, served from Annexus Health's own custom domain. Its discovery document is published anonymously at /.well-k
  name: AssistPoint Identity (OpenID Connect)
  slug: assistpoint-identity
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: https://www.annexushealth.com/
- group: company
  title: ''
  type: About
  url: https://www.annexushealth.com/about/
- group: docs
  title: ''
  type: Documentation
  url: https://www.annexushealth.com/assistpoint/
- group: operate
  title: ''
  type: Support
  url: https://www.annexushealth.com/customer-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.annexushealth.com/provider-faqs/
- group: company
  title: ''
  type: Blog
  url: https://www.annexushealth.com/insights/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.annexushealth.com/feed/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.annexushealth.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.annexushealth.com/cookie-policy/
- group: start
  title: ''
  type: SignUp
  url: https://www.annexushealth.com/contact/
- group: start
  title: ''
  type: Login
  url: https://login.live.annexushealth.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.annexushealth.com/
- group: auth
  href: https://artifacts.apis.io/annexus-health/security/annexus-health-trust-center.yml
  title: ''
  type: Compliance
  url: security/annexus-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/annexus-health/security/annexus-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/annexus-health-domain-security.yml
- group: design
  href: https://artifacts.apis.io/annexus-health/conformance/annexus-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/annexus-health-conformance.yml
- group: design
  href: https://artifacts.apis.io/annexus-health/lifecycle/annexus-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/annexus-health-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/annexus-health/packages/annexus-health-packages.yml
  title: ''
  type: Packages
  url: packages/annexus-health-packages.yml
- group: agent
  href: https://artifacts.apis.io/annexus-health/llms/annexus-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/annexus-health-llms.txt
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/annexushealth
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/annexushealth/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCLKjak9CEP1Z9DjIjV2op9g
- group: other
  href: https://artifacts.apis.io/annexus-health/privacy/annexus-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/annexus-health-privacy-policy.yml
created: '2026-08-06'
description: 'Annexus Health is a privately held healthcare technology company headquartered in Cranberry Township, Pennsylvania that builds software to reduce the administrative burden of patient financial navigation across the patient access journey. Its flagship platform, AssistPoint, is an enterprise workflow application used by financial counselors and patient advocates at provider organizations to proactively identify, enroll in, and manage copay assistance, charitable foundation grants, and manufacturer patient support programs. A companion integration layer, AP Connect, creates a two-way secure information exchange between life science and foundation patient support programs and AssistPoint, digitally integrating enrollment, e-signature, and real-time award balance updates. Annexus Health also publishes Adparo, a patient financial navigation service offering. The company reports AssistPoint is licensed by 165+ healthcare organizations across 4,200+ sites of care and has processed
  more than $6 billion in patient financial assistance awards since 2018. Its integration and developer surface is partner-only: AP Connect is delivered through direct life science and foundation partnerships rather than a public developer program, and no public API reference or machine-readable specification is published. The publicly reachable machine-readable surface is the AssistPoint identity tier — an OpenID Connect authorization server on the company''s own custom domain — plus a SafeBase-hosted trust center carrying its HITRUST r2 certification.'
image: https://www.annexushealth.com/wp-content/uploads/2019/06/AnnexusHealth_logo_NAV-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.annexushealth.com over HTTP.
  name: Annexus Health MCP Server
  slug: annexus-health
modified: '2026-08-06'
name: Annexus Health
nav: Providers
network: true
overview: 'Annexus Health is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Tech, Patient Access, and Financial Assistance.


  Annexus Health''s developer surface includes documentation, support, engineering blog, signup flow, YouTube channel, and 17 more developer resources.'
random_paper: 5
scopes:
- name: Annexus Health Scopes
  scope_count: 14
  slug: annexus-health-scopes
  summary_line: 14 scopes
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 12.1
      score: 25.1
      weight: 0.15
    base: 22.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.45
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.5
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/annexus-health/annexus-health-2026-08-07T161419.png
security:
- kind: authentication
  name: Annexus Health Authentication
  slug: annexus-health-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Annexus Health Domain Security
  slug: annexus-health-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Annexus Health Trust Center
  slug: annexus-health-trust-center
  summary_line: HITRUST Risk-based, 2-year (r2) Certification
slug: annexus-health
tags:
- Company
- Healthcare
- Health Tech
- Patient Access
- Financial Assistance
- Oncology
- Revenue Cycle
- Copay Assistance
- Identity
- HITRUST
website: https://www.annexushealth.com/
---
