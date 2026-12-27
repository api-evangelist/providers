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
- group: company
  title: ''
  type: BlogRSS
  url: https://arcusbio.com/feed/
- group: company
  title: ''
  type: Website
  url: http://arcusbio.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arcusbio.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/arcus-biosciences/llms/arcus-biosciences-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arcus-biosciences-llms.txt
- group: auth
  href: https://artifacts.apis.io/arcus-biosciences/security/arcus-biosciences-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arcus-biosciences-domain-security.yml
- group: other
  href: https://artifacts.apis.io/arcus-biosciences/privacy/arcus-biosciences-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/arcus-biosciences-privacy-policy.yml
created: '2026-07-17'
description: Arcus Biosciences is a clinical-stage biopharmaceutical company focused on developing differentiated cancer immunotherapies, headquartered in Hayward, California. Its pipeline pairs multiple novel molecules across intra-tumoral immune pathways, including the HIF-2a inhibitor casdatifan, the CD73 inhibitor quemliclustat, the anti-TIGIT antibody domvanalimab, the anti-PD-1 antibody zimberelimab, and the CD39 inhibitor AB598. Surfaced as a portfolio company of GV and added to the API Evangelist network as a life-sciences company profile. Arcus publishes an agent-facing surface (llms.txt, an AI content map, and an Organization schema) but no public developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/arcus-biosciences.png
layout: provider
modified: '2026-10-06'
name: Arcus Biosciences
nav: Providers
network: true
overview: Arcus Biosciences is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Pharmaceuticals, and Oncology.
random_paper: 26
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.01
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arcus-biosciences/arcus-biosciences-2026-07-25T201108.png
security:
- kind: domain-security
  name: Arcus Biosciences Domain Security
  slug: arcus-biosciences-domain-security
  summary_line: TLSv1.3 · DMARC
slug: arcus-biosciences
tags:
- Company
- Life Sciences
- Biotechnology
- Pharmaceuticals
- Oncology
- Immunotherapy
- Cancer
- Clinical Trials
website: http://arcusbio.com
---
