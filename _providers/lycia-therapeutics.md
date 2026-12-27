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
  href: https://artifacts.apis.io/lycia-therapeutics/security/lycia-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lycia-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lycia-therapeutics/llms/lycia-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lycia-therapeutics-llms.txt
- group: agent
  href: https://artifacts.apis.io/lycia-therapeutics/well-known/lycia-therapeutics-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/lycia-therapeutics-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://lyciatx.com/
- group: company
  title: ''
  type: About
  url: https://lyciatx.com/about/overview/
- group: company
  title: ''
  type: Blog
  url: https://lyciatx.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://lyciatx.com/feed/
- group: operate
  title: ''
  type: Contact
  url: https://lyciatx.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lyciatx.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lyciatx.com/privacy-policy/
- group: company
  title: ''
  type: Careers
  url: https://lyciatx.com/careers/
- group: company
  title: ''
  type: Investors
  url: https://lyciatx.com/about/investors/
- group: other
  title: ''
  type: Team
  url: https://lyciatx.com/about/team/
- group: other
  title: ''
  type: Technology
  url: https://lyciatx.com/technology/lytac-platform/
- group: company
  title: ''
  type: Partnering
  url: https://lyciatx.com/about/partnering/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lycia-therapeutics
- group: other
  title: ''
  type: StockMarketplace
  url: https://forgeglobal.com/lycia-therapeutics_stock/
- group: commercial
  href: https://artifacts.apis.io/lycia-therapeutics/terms/lycia-therapeutics-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lycia-therapeutics-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lycia-therapeutics/privacy/lycia-therapeutics-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lycia-therapeutics-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lycia-therapeutics/eligibility/lycia-therapeutics-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lycia-therapeutics-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lycia-therapeutics/ai-preferences/lycia-therapeutics-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lycia-therapeutics-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lycia-therapeutics/data-license/lycia-therapeutics-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lycia-therapeutics-data-license.yml
created: '2026-08-04'
description: Lycia Therapeutics is a South San Francisco, California biotechnology company developing a new class of targeted protein degradation medicines built on its proprietary lysosomal targeting chimera (LYTAC) platform, which originated in the Stanford University laboratory of Nobel laureate Carolyn Bertozzi, Ph.D. LYTAC molecules bind a disease-driving extracellular protein and shuttle it into the cell for destruction by the lysosome, allowing Lycia to pursue circulating and membrane-bound proteins that conventional small molecules and antibodies have been unable to drug. The company is led by President and Chief Executive Officer Aetna Wun Trombley, Ph.D., is backed by Versant Ventures, Redmile Group, Venrock, RTW and Blue Owl among others, and has partnered with Eli Lilly and Company to discover and develop LYTAC degraders. Lycia is a privately held, research-stage therapeutics company; it publishes no public developer program, API, or machine-readable API artifacts.
image: https://lyciatx.com/wp-content/uploads/2024/10/lycia-logo.png
layout: provider
modified: '2026-08-04'
name: Lycia Therapeutics
nav: Providers
network: true
overview: 'Lycia Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Therapeutics, Drug Discovery, and Protein Degradation.


  Lycia Therapeutics'' developer surface includes engineering blog and 21 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 12.1
      score: 6.9
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.6
  coverage:
    artifact_dirs: 13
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
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lycia-therapeutics/lycia-therapeutics-2026-08-07T171902.png
security:
- kind: domain-security
  name: Lycia Therapeutics Domain Security
  slug: lycia-therapeutics-domain-security
  summary_line: TLSv1.3
slug: lycia-therapeutics
tags:
- Company
- Biotechnology
- Therapeutics
- Drug Discovery
- Protein Degradation
- Life Sciences
- Healthcare
- Pharmaceuticals
website: https://lyciatx.com/
---
