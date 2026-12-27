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
  type: Website
  url: https://intervenn.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intervenn.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://intervenn.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://intervenn.com/news-and-events/
- group: auth
  href: https://artifacts.apis.io/intervenn/security/intervenn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intervenn-domain-security.yml
- group: other
  href: https://artifacts.apis.io/intervenn/privacy/intervenn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/intervenn-privacy-policy.yml
created: '2026-07-17'
description: InterVenn Biosciences is a digital-biology company applying artificial intelligence and mass spectrometry to glycoproteomics, the large-scale study of glycosylated proteins, to discover novel biomarkers for precision medicine. Its proprietary platform integrates liquid chromatography and tandem mass spectrometry (LC-MS) with AI-driven analysis (including the OpenPIP software) to identify and quantify glycopeptides and glycan structures across complex diseases such as cancer. Surfaced as a portfolio company of amplify-partners and softbank-vision-fund and added to the API Evangelist network. InterVenn publishes no public developer API, portal, or specifications as of this enrichment pass; this profile carries company identity and domain-security posture only.
image: https://intervenn.com/images/intervenn-favicon1.jpg
layout: provider
modified: '2026-07-19'
name: InterVenn
nav: Providers
network: true
overview: 'InterVenn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Biology, Glycoproteomics, Proteomics, and Mass Spectrometry.


  InterVenn''s developer surface includes support, engineering blog, and 4 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.12
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/intervenn/intervenn-2026-07-25T222712.png
security:
- kind: domain-security
  name: InterVenn Domain Security
  slug: intervenn-domain-security
  summary_line: TLSv1.3 · HSTS
slug: intervenn
tags:
- Company
- Digital Biology
- Glycoproteomics
- Proteomics
- Mass Spectrometry
- Precision Medicine
- Biomarkers
- Artificial Intelligence
- Life Sciences
website: https://intervenn.com
---
