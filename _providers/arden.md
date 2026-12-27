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
  href: https://artifacts.apis.io/arden/security/arden-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arden-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ardentech.ai/
- group: company
  title: ''
  type: About
  url: https://ardentech.ai/about
- group: company
  title: ''
  type: Blog
  url: https://ardentech.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ardentech.ai/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ardentech.ai/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ardeninc/
- group: agent
  href: https://artifacts.apis.io/arden/llms/arden-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arden-llms.txt
- group: commercial
  href: https://artifacts.apis.io/arden/terms/arden-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/arden-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/arden/privacy/arden-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arden-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/arden/eligibility/arden-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/arden-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/arden/ai-preferences/arden-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/arden-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/arden/data-license/arden-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/arden-data-license.yml
created: '2026-07-17'
description: Arden (Arden AI, Inc.) is an AI-native platform for internal audit and SOX compliance teams, backed by Y Combinator and based in San Francisco. Arden builds AI agents that automatically pull evidence from a company's stack, run end-to-end SOX ITGC and business-process control (BPC) testing, follow up with control owners, and produce reviewer-ready workpapers that external auditors will accept - work that historically ran on spreadsheets and screenshots over weeks. The platform advertises read-only access by default with approval gates before any system writes, integrations across 20+ enterprise systems (Workday, Okta, NetSuite, and others), full-population or sample-based control testing with exception flagging, and full traceability from each conclusion back to the source evidence. Arden targets regulated, compliance-critical institutions performing automated SOX 404(a) testing. Arden does not currently publish a public developer API, OpenAPI definition, SDKs, or developer
  documentation; this profile is maintained as an API Evangelist network lead and will be enriched further as a public API surface emerges.
image: https://ardentech.ai/arden-logo.png
layout: provider
modified: '2026-07-18'
name: Arden
nav: Providers
network: true
overview: 'Arden is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Internal Audit, SOX Compliance, Audit Automation, and GRC.


  Arden''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arden/arden-2026-07-25T201115.png
security:
- kind: domain-security
  name: Arden Domain Security
  slug: arden-domain-security
  summary_line: TLSv1.3 · HSTS
slug: arden
tags:
- Company
- Internal Audit
- SOX Compliance
- Audit Automation
- GRC
- Artificial Intelligence
- AI Agents
- Financial Reporting
- Y Combinator
website: https://ardentech.ai/
---
