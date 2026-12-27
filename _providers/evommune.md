---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.evommune.com/
- group: company
  title: ''
  type: About
  url: https://www.evommune.com/about-us/
- group: operate
  title: ''
  type: Contact
  url: https://www.evommune.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.evommune.com/wp-content/uploads/2023/12/Evommune_privacy-statement_for_website.pdf
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.evommune.com/wp-content/uploads/2023/12/Evommune_privacy-statement_for_website.pdf
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.evommune.com/
- group: operate
  title: ''
  type: PressReleases
  url: https://ir.evommune.com/news-events/press-releases
- group: company
  title: ''
  type: Careers
  url: https://www.evommune.com/job-openings/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evommune/
- group: other
  title: ''
  type: Pipeline
  url: https://www.evommune.com/development-pipeline/
- group: other
  title: ''
  type: Publications
  url: https://www.evommune.com/publications-posters/
- group: auth
  href: https://artifacts.apis.io/evommune/security/evommune-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evommune-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/evommune/llms/evommune-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evommune-llms.txt
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/evommune_stock/
- group: commercial
  href: https://artifacts.apis.io/evommune/terms/evommune-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/evommune-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/evommune/privacy/evommune-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/evommune-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/evommune/eligibility/evommune-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/evommune-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/evommune/ai-preferences/evommune-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/evommune-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/evommune/data-license/evommune-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/evommune-data-license.yml
coverage:
  checked: '2026-08-12'
  detail: 'Evommune is a clinical-stage biopharmaceutical company (Nasdaq: EVMN) whose entire public surface is a WordPress marketing site and a hosted investor-relations portal — there is no developer section, no GitHub organization, no package on any registry, and every OpenAPI/GraphQL/MCP/agent-card path probed on both hosts returned 404; the only HTTP 200 API-shaped response is the stock WordPress REST API at /wp-json/, which is default CMS infrastructure rather than a product Evommune publishes.'
  evidence:
  - status: 404
    url: https://www.evommune.com/openapi.json
  - status: 404
    url: https://www.evommune.com/.well-known/agent-card.json
  - status: 404
    url: https://ir.evommune.com/llms.txt
  - status: 404
    url: https://api.github.com/orgs/evommune
  - status: 200
    url: https://www.evommune.com/wp-json/
  reason: not-a-software-company
  state: none
created: '2026-08-12'
description: 'Evommune, Inc. (Nasdaq: EVMN) is a clinical-stage biopharmaceutical company headquartered in Palo Alto, California, discovering and developing therapies that target the key drivers of chronic inflammatory disease. Founded in 2020 by the team behind Dermira, the company applies a human tissue-based translational approach to immunology and is advancing a clinical pipeline that includes EVO756, an oral small-molecule MRGPRX2 antagonist in Phase 2b development for chronic spontaneous urticaria and migraine prophylaxis, and an IL-18 binding protein fusion program licensed from AprilBio. Evommune publishes no developer program, no public API and no machine-readable API contract; its public web presence is a WordPress marketing site plus a hosted investor-relations portal.'
image: https://www.evommune.com/wp-content/uploads/2023/12/Evommune-blue-logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at www.evommune.com over HTTP.
  name: Evommune MCP Server
  slug: evommune
modified: '2026-08-12'
name: Evommune
nav: Providers
network: true
overview: Evommune is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Immunology.
random_paper: 36
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.87
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 0.0
    discoverability: 60.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.9
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evommune/evommune-2026-09-02T145446.png
security:
- kind: domain-security
  name: Evommune Domain Security
  slug: evommune-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: evommune
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Immunology
- Drug Development
- Clinical Trials
- Healthcare
website: https://www.evommune.com/
---
