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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/dryft/security/dryft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dryft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dryft.ai/
- group: company
  title: ''
  type: Blog
  url: https://dryft.ai/blog
- group: company
  title: ''
  type: About
  url: https://dryft.ai/manifesto
- group: other
  title: ''
  type: Team
  url: https://dryft.ai/team
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/dryft
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dryft.ai/terms
- group: other
  title: ''
  type: Imprint
  url: https://dryft.ai/imprint
- group: operate
  title: ''
  type: Support
  url: mailto:contact@dryft.ai
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/dryft-hq
- group: company
  title: ''
  type: Twitter
  url: https://x.com/DryftHQ
- group: commercial
  href: https://artifacts.apis.io/dryft/terms/dryft-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dryft-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dryft/eligibility/dryft-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dryft-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dryft/ai-preferences/dryft-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dryft-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dryft/data-license/dryft-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dryft-data-license.yml
created: '2026-07-17'
description: Dryft, Inc. is a Palo Alto, California startup building an AI operating system for manufacturing operations. The platform pairs context-aware, agent-based intelligence with mathematical optimization to mimic, optimize, and automate complex human decisions across the shop floor and supply chain. Dryft reads operational data from existing ERPs and inventory systems, identifies issues such as late items or stockouts, and autonomously recommends and executes actions like adjusting order quantities and safety stocks or following up with suppliers. The company frames this as a shift from static Enterprise Resource Planning to Enterprise Resource Automation, freeing planners to focus on strategy over administrative work. Founded in 2024 by CEO Anna-Julia Storch and CTO Leonie Freisinger, Dryft raised a $5M round led by General Catalyst with participation from Neo and Sandberg Bernthal Venture Partners. Dryft does not currently publish a public developer API, SDKs, or documentation;
  this profile captures its company identity in the API Evangelist network.
image: https://framerusercontent.com/images/OoC7zjfC9xbmyDhyzFkUW7H2kg.png
layout: provider
modified: '2026-07-18'
name: Dryft
nav: Providers
network: true
overview: 'Dryft is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Manufacturing, Supply Chain, and Procurement.


  Dryft''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 10.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.6
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dryft/dryft-2026-07-25T212431.png
security:
- kind: domain-security
  name: Dryft Domain Security
  slug: dryft-domain-security
  summary_line: TLSv1.3 · HSTS
slug: dryft
tags:
- Company
- Artificial Intelligence
- Manufacturing
- Supply Chain
- Procurement
- Automation
- ERP
- AI Agents
website: https://dryft.ai/
---
