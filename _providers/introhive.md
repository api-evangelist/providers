---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The OAuth 2.0 authorization surface in front of the Introhive platform. Introhive publishes an RFC 8414 OAuth 2.0 Authorization Server Metadata document at /.well-known/oauth-authorization-server on e
  name: Introhive Platform OAuth
  slug: introhive-platform-oauth
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.introhive.com/
- group: start
  title: ''
  type: Login
  url: https://app.introhive.com/
- group: operate
  title: ''
  type: Support
  url: https://help.introhive.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.introhive.com/resources/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.introhive.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Introhive
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.introhive.com/privacy-policy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.introhive.com/cookies/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.introhive.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.introhive.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/introhive/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/introhive
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCs-fQFJtaAnsQge3G8smXOw
- group: agent
  href: https://artifacts.apis.io/introhive/well-known/introhive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/introhive-well-known.yml
- group: auth
  href: https://artifacts.apis.io/introhive/authentication/introhive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/introhive-authentication.yml
- group: design
  href: https://artifacts.apis.io/introhive/conformance/introhive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/introhive-conformance.yml
- group: auth
  href: https://artifacts.apis.io/introhive/security/introhive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/introhive-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/introhive/security/introhive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/introhive-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/introhive/security/introhive-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/introhive-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/introhive/llms/introhive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/introhive-llms.txt
- group: other
  href: https://artifacts.apis.io/introhive/privacy/introhive-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/introhive-privacy-policy.yml
created: '2026-08-01'
description: Introhive is a relationship intelligence and CRM data automation platform used primarily by professional services firms — law, accounting, consulting and the built environment — to remove manual CRM data entry. It passively mines employee email and calendar systems to build a firm-wide relationship graph of who knows whom and how strong each relationship is, then cleans, de-duplicates and enriches contact, company and activity records before writing them back into the system of record. Introhive integrates with Salesforce, Microsoft Dynamics 365, HubSpot and legal/accounting practice systems, and surfaces the resulting intelligence through a relationship portal, digest emails and CRM-embedded apps. The company is headquartered in Fredericton, New Brunswick, Canada, and operates regional platform instances for the US, Canada and the UK.
image: https://www.introhive.com/wp-content/uploads/2025/09/Favicon256.png
layout: provider
modified: '2026-08-01'
name: Introhive
nav: Providers
network: true
overview: 'Introhive is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Relationship Intelligence, CRM, Data Automation, and Contact Management.


  Introhive''s developer surface includes support, engineering blog, YouTube channel, authentication, and 17 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 23.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.24
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 18.6
    discoverability: 83.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 26.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/introhive/introhive-2026-08-07T170750.png
security:
- kind: authentication
  name: Introhive Authentication
  slug: introhive-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Introhive Domain Security
  slug: introhive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Introhive Vulnerability Disclosure
  slug: introhive-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Introhive Trust Center
  slug: introhive-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, ISO/IEC 27001 Statement of Applicability, CSA STAR Level 1, Cyber Essentials Plus, TRUSTe
slug: introhive
tags:
- Company
- Relationship Intelligence
- CRM
- Data Automation
- Contact Management
- Data Quality
- Professional Services
- Sales
- Data Enrichment
website: https://www.introhive.com/
---
