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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.worldover.io/
- group: company
  title: ''
  type: Blog
  url: https://worldover.io/blog
- group: build
  title: ''
  type: Integrations
  url: https://worldover.io/integrations
- group: company
  title: ''
  type: Careers
  url: https://worldover.io/careers
- group: operate
  title: ''
  type: Contact
  url: https://worldover.io/contact
- group: start
  title: ''
  type: Login
  url: https://app.worldover.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://worldover.io/legal/worldover-terms-of-use.pdf
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/worldover
- group: agent
  href: https://artifacts.apis.io/worldover/llms/worldover-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worldover-llms.txt
- group: auth
  href: https://artifacts.apis.io/worldover/security/worldover-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/worldover-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/worldover/security/worldover-trust-center.yml
  title: ''
  type: Compliance
  url: security/worldover-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/worldover/security/worldover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldover-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/worldover/terms/worldover-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/worldover-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/worldover/compliance/worldover-compliance.yml
  title: ''
  type: Attestations
  url: compliance/worldover-compliance.yml
- group: other
  href: https://artifacts.apis.io/worldover/eligibility/worldover-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/worldover-eligibility.yml
created: '2026-07-17'
description: Worldover is the AI operating system for chemicals and cosmetics companies, replacing fragmented ERP, PLM, QMS, LIMS, and regulatory tools with one AI-orchestrated system custom-built around each team's workflows. Powered by Willow, its chemical and regulatory intelligence engine, it runs AI agents for demand planning, regulatory monitoring, quality, formulation R&D, supply chain, SDS authoring, and PLM updates. Headquartered in London and backed by Index Ventures, Chalfen, and EF, Worldover serves beauty brands, manufacturers, ingredient providers, distributors, and pharma and supplements companies. No public developer API is published.
image: https://worldover.io/webclip.png
layout: provider
modified: '2026-07-21'
name: Worldover
nav: Providers
network: true
overview: 'Worldover is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business Applications, Cosmetics, Chemicals, and Regulatory Compliance.


  Worldover''s developer surface includes engineering blog and 14 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.73
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/worldover/worldover-2026-09-02T171004.png
security:
- kind: domain-security
  name: Worldover Domain Security
  slug: worldover-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Worldover Trust Center
  slug: worldover-trust-center
  summary_line: SOC 2
slug: worldover
tags:
- Company
- Business Applications
- Cosmetics
- Chemicals
- Regulatory Compliance
- Quality Management
- ERP
- Artificial Intelligence
website: https://www.worldover.io/
---
