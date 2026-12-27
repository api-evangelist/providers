---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/corma/security/corma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corma.io/
- group: docs
  title: ''
  type: Documentation
  url: https://support.corma.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.corma.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.corma.io/blog
- group: start
  title: ''
  type: Signup
  url: https://app.corma.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.corma.io/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://support.corma.io/docs
- group: build
  title: ''
  type: Integrations
  url: https://support.corma.io/docs
- group: company
  title: ''
  type: About
  url: https://www.corma.io/company/about-us
- group: operate
  title: ''
  type: Support
  url: https://support.corma.io/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://changelog.corma.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corma.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corma.io/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getcorma
created: '2026-03-16'
description: Corma is a SaaS license and access governance platform for modern IT teams that automates SaaS discovery, access reviews, provisioning, and deprovisioning. Recognized in the 2025 Gartner Magic Quadrant for SaaS Management Platforms, Corma helps organizations centralize all applications in one place, identify shadow IT, and reduce software spend by 10 to 15 percent. Corma offers extensive native integrations with identity providers (Microsoft Entra ID, Okta, Google Workspace), HR platforms (Workday, BambooHR, Personio), financial tools (Spendesk, Qonto, Pennylane, Agicap), and productivity and business tools (Slack, Notion, Salesforce, HubSpot, Zendesk). A public developer API is not currently published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/corma.png
layout: provider
modified: '2026-04-28'
name: Corma
nav: Providers
network: true
overview: 'Corma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Access Governance, Cost Optimization, Deprovisioning, Identity and Access Management, and License Management.


  Corma''s developer surface includes documentation, pricing, engineering blog, signup flow, getting-started guide, support, changelog, and 8 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 8.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.05
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/corma/corma-2026-06-20T175030.png
security:
- kind: domain-security
  name: Corma Domain Security
  slug: corma-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: corma
tags:
- Access Governance
- Cost Optimization
- Deprovisioning
- Identity and Access Management
- License Management
- Provisioning
- SaaS Management
- SaaS Operations
- Shadow IT
- SMP
website: https://www.corma.io/
---
