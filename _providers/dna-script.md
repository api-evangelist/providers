---
access_model:
  confidence: low
  gated: none
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The GraphQL API behind DNA Script's SYNTAX Console Software — the fleet-management layer customers use to design plate templates, upload oligo sequence files, schedule and start synthesis runs, monito
  name: DNA Script SYNTAX Console GraphQL API
  slug: syntax-console
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/dna-script/security/dna-script-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dna-script-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/dna-script/well-known/dna-script-well-known.yml
  title: ''
  type: WellKnownProbe
  url: well-known/dna-script-well-known.yml
- group: agent
  href: https://artifacts.apis.io/dna-script/llms/dna-script-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dna-script-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.dnascript.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/dna-script-stock
- group: other
  title: ''
  type: Products
  url: https://www.dnascript.com/products/
- group: other
  title: ''
  type: KnowledgeHub
  url: https://www.dnascript.com/resources/
- group: operate
  title: ''
  type: FAQ
  url: https://www.dnascript.com/resources/faq/
- group: operate
  title: ''
  type: Support
  url: https://www.dnascript.com/resources/support/
- group: company
  title: ''
  type: Blog
  url: https://www.dnascript.com/blog/
- group: company
  title: ''
  type: News
  url: https://www.dnascript.com/company/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dnascript.com/wp-content/uploads/2021/03/DNA-SCRIPT-PRIVACY-POLICY.pdf
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.dnascript.com/wp-content/uploads/2021/03/DNA-SCRIPT-COOKIES-POLICY.pdf
- group: other
  title: ''
  type: QualityPolicy
  url: https://www.dnascript.com/resources/quality-policy/
- group: other
  title: ''
  type: Patents
  url: https://www.dnascript.com/products/patents/
- group: start
  title: ''
  type: Login
  url: https://syntax.dnascript.com/
- group: operate
  title: ''
  type: ContactUs
  url: https://www.dnascript.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.dnascript.com/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dna-script/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/dnascript
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCxFbsx6YvSeqMM9oFzwaXQg
- group: other
  href: https://artifacts.apis.io/dna-script/privacy/dna-script-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dna-script-privacy-policy.yml
created: '2026-08-04'
description: DNA Script is a synthetic-biology company founded in 2014 in Paris, France, with US operations in South San Francisco, that pioneered Enzymatic DNA Synthesis (EDS) — a water-based, template-free, lower-carbon alternative to phosphoramidite chemistry. Its flagship product, the SYNTAX System, is a benchtop DNA printer that synthesizes, desalts, quantifies and normalizes up to 96 custom oligonucleotides in parallel (up to 120 nt on-instrument, up to 500 nt via ordered EDS oligos), giving laboratories same-day, on-premise production of custom DNA. The instrument is paired with SYNTAX System Software on the instrument touchscreen and a separate Console Software layer — offered cloud-hosted or on-premises — through which customers upload sequence files, design plate templates, schedule and monitor synthesis runs across a fleet of instruments, track reagent and consumable levels, and review run reports. The company also markets the ENCODEX DNA biomanufacturing platform for larger-scale
  enzymatic DNA production. DNA Script publishes no public developer portal, no OpenAPI and no documented API program; the Console Software is reached through a customer-authenticated GraphQL endpoint at syntax.dnascript.com.
image: https://www.dnascript.com/wp-content/uploads/2025/01/DNA_Script_Logo_RedWhite.png
layout: provider
modified: '2026-08-04'
name: DNA Script
nav: Providers
network: true
overview: 'DNA Script is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Synthetic Biology, Life Sciences, and DNA Synthesis.


  DNA Script''s developer surface includes FAQ, support, engineering blog, product news, YouTube channel, and 17 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 23.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.06
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 4.5
    contract_quality: 40.2
    developer_ergonomics: 7.0
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 23.1
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dna-script/dna-script-2026-08-07T164437.png
security:
- kind: authentication
  name: DNA Script Authentication
  slug: dna-script-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: DNA Script Domain Security
  slug: dna-script-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dna-script
tags:
- Company
- Biotechnology
- Synthetic Biology
- Life Sciences
- DNA Synthesis
- Laboratory Instruments
- Genomics
- Scientific Computing
- GraphQL
website: https://www.dnascript.com/
---
