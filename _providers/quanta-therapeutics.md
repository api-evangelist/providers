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
  url: https://www.quantatx.com/
- group: company
  title: ''
  type: About
  url: https://www.quantatx.com/#about
- group: other
  title: ''
  type: Team
  url: https://www.quantatx.com/#leadership
- group: other
  title: ''
  type: Science
  url: https://www.quantatx.com/#platform
- group: other
  title: ''
  type: Products
  url: https://www.quantatx.com/#pipeline
- group: other
  title: ''
  type: Research
  url: https://www.quantatx.com/pipeline/investigational-agents/
- group: company
  title: ''
  type: News
  url: https://www.quantatx.com/#news
- group: company
  title: ''
  type: Careers
  url: https://www.quantatx.com/#careers
- group: operate
  title: ''
  type: Contact
  url: https://www.quantatx.com/#contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quanta-therapeutics
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/quanta-therapeutics_stock/
- group: auth
  href: https://artifacts.apis.io/quanta-therapeutics/security/quanta-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quanta-therapeutics-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/quanta-therapeutics/llms/quanta-therapeutics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quanta-therapeutics-llms.txt
coverage:
  checked: '2026-08-05'
  detail: Quanta Therapeutics is a clinical-stage oncology drug developer whose product is a small molecule, not software; its entire corporate presence is one static HTML page served from Apache, where /about/, /platform/, /pipeline/, /news/, /careers/ and /contact/ all return the identical 33,984-byte document, and no api./developer./docs.quantatx.com subdomain resolves in DNS.
  evidence:
  - status: 404
    url: https://www.quantatx.com/openapi.json
  - status: 404
    url: https://www.quantatx.com/llms.txt
  - status: 404
    url: https://www.quantatx.com/.well-known/agent-card.json
  - status: 404
    url: https://www.quantatx.com/graphql
  - status: 404
    url: https://www.quantatx.com/wp-json/
  - status: 0
    url: https://api.quantatx.com/
  reason: not-a-software-company
  state: none
created: '2026-08-05'
description: 'Quanta Therapeutics is a privately held, clinical-stage biopharmaceutical company founded in 2018 and headquartered at 2 Tower Place in South San Francisco, California, with a second site in Radnor, Pennsylvania. It develops oral allosteric small-molecule medicines for RAS-driven cancers by targeting the protein-protein interactions that drive oncogenic RAS signaling, an approach the company describes as conformational blockade of RAS. Its discovery engine is a proprietary high-throughput Second Harmonic Generation (SHG) optical platform that detects subtle protein conformational changes and so surfaces allosteric modulators of signaling complexes that conventional binding assays miss. The clinical pipeline is a set of direct multi-KRAS inhibitors: QTX3034, a G12D-preferring oral multi-KRAS inhibitor in Phase 1 as monotherapy and in combination with cetuximab in KRAS G12D-mutant solid tumors; QTX3544, a G12V-preferring multi-KRAS inhibitor cleared for IND in January 2025; and
  QTX3046, which dosed its first patient in a Phase 1/1b trial in June 2024. Indications span pancreatic, colorectal, lung and endometrial cancers. The company announced a $60 million Series C in October 2021 and a Series D of over $50 million in May 2023 led by Avidity Partners alongside Sofinnova Investments, Vida Ventures, Surveyor Capital, Longitude Capital and AbbVie Ventures. Quanta Therapeutics runs no developer program and publishes no public API. Its corporate site is a single static HTML document served from Apache with anchor-based sections; probes for OpenAPI, GraphQL, MCP, llms.txt and every /.well-known/ discovery path returned HTTP 404, and no api./developer./docs. subdomain resolves.'
image: https://www.quantatx.com/themes/default/images/logo.svg
layout: provider
modified: '2026-08-05'
name: Quanta Therapeutics
nav: Providers
network: true
overview: 'Quanta Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Life Sciences, and Oncology.


  Quanta Therapeutics'' developer surface includes product news and 12 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 3.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.37
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 49.1
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/quanta-therapeutics/quanta-therapeutics-2026-09-02T152605.png
security:
- kind: domain-security
  name: Quanta Therapeutics Domain Security
  slug: quanta-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: quanta-therapeutics
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Life Sciences
- Oncology
- Drug Discovery
- Precision Medicine
- Clinical Trials
- Healthcare
website: https://www.quantatx.com/
---
