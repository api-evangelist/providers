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
  href: https://artifacts.apis.io/enzo-biochem/security/enzo-biochem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enzo-biochem-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/enzo-biochem/llms/enzo-biochem-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enzo-biochem-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.enzo.com/
- group: operate
  title: ''
  type: Support
  url: https://www.enzo.com/help/
- group: company
  title: ''
  type: Blog
  url: https://www.enzo.com/resources/blogs/
- group: start
  title: ''
  type: Login
  url: https://www.enzo.com/my-account/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enzo.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enzo.com/legal/terms-conditions/
- group: commercial
  href: https://artifacts.apis.io/enzo-biochem/terms/enzo-biochem-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enzo-biochem-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enzo-biochem/privacy/enzo-biochem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enzo-biochem-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enzo-biochem/eligibility/enzo-biochem-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enzo-biochem-eligibility.yml
created: '2026-07-17'
description: Enzo Biochem, Inc. (operating as Enzo Life Sciences) is a life sciences company specializing in labeling and detection technologies for biomedical research and drug development. Trading under the tagline "Scientists Enabling Scientists," Enzo develops and manufactures research reagents and assays including AMPIVIEW RNA probes for in-situ hybridization and FISH, antibodies, ELISA immunoassays, immunohistochemistry (IHC) products, and CELLESTIAL cell-based assays. Its biopharma arm provides drug discovery services, target identification and validation, assay development, in vitro toxicology, and GMP manufacturing. Products are sold through an online catalog and account portal at enzo.com rather than a public developer API. This profile was added to the API Evangelist network as a stub company lead and enriched with the identity, website, and domain-security posture that could be verified from public sources.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/enzo-biochem.png
layout: provider
modified: '2026-07-19'
name: Enzo Biochem
nav: Providers
network: true
overview: 'Enzo Biochem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Research Reagents, and Diagnostics.


  Enzo Biochem''s developer surface includes support, engineering blog, and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enzo-biochem/enzo-biochem-2026-07-25T213455.png
security:
- kind: domain-security
  name: Enzo Biochem Domain Security
  slug: enzo-biochem-domain-security
  summary_line: TLSv1.3 · DMARC
slug: enzo-biochem
tags:
- Company
- Life Sciences
- Biotechnology
- Research Reagents
- Diagnostics
- Drug Discovery
- Immunoassays
- Laboratory
website: https://www.enzo.com/
---
