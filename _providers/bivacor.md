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
  href: https://artifacts.apis.io/bivacor/security/bivacor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bivacor-domain-security.yml
- group: design
  href: https://artifacts.apis.io/bivacor/conformance/bivacor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bivacor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bivacor/llms/bivacor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bivacor-llms.txt
- group: company
  title: ''
  type: Website
  url: https://bivacor.com/
- group: company
  title: ''
  type: Blog
  url: https://bivacor.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://bivacor.com/feed/
- group: company
  title: ''
  type: Press
  url: https://bivacor.com/media-coverage/
- group: other
  title: ''
  type: Publications
  url: https://bivacor.com/publications/
- group: company
  title: ''
  type: Careers
  url: https://jobs.ashbyhq.com/bivacor-inc
- group: operate
  title: ''
  type: Contact
  url: https://bivacor.com/#contact
- group: operate
  title: ''
  type: Support
  url: mailto:admin@bivacor.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bivacor-pty-ltd
- group: company
  title: ''
  type: Twitter
  url: https://x.com/bivacor
- group: other
  title: ''
  type: SecondaryMarket
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-08-07'
  detail: BiVACOR is a clinical-stage medical device manufacturer whose product is an implantable titanium total artificial heart, not software; bivacor.com is a single-page WordPress marketing site whose 15-URL sitemap contains no developer, API or documentation path, and api./developer./docs./portal./status.bivacor.com have no DNS record at all - the only 200 on any contract-discovery path is /wp-json/, the stock WordPress REST API that ships enabled by default and is not a product API.
  evidence:
  - status: 404
    url: https://bivacor.com/openapi.json
  - status: 404
    url: https://bivacor.com/.well-known/agent-card.json
  - status: 404
    url: https://bivacor.com/.well-known/security.txt
  - status: 404
    url: https://bivacor.com/llms.txt
  - status: 200
    url: https://bivacor.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-07'
description: BiVACOR, Inc. is a privately held, clinical-stage medical device company with corporate operations in Huntington Beach, California, clinical operations in Houston, Texas, and engineering operations on the Gold Coast, Queensland, Australia. It develops the BiVACOR Total Artificial Heart (TAH), a titanium biventricular rotary blood pump built around a single magnetically levitated rotor with a dual-sided impeller that replaces both ventricles of a failing heart, with no valves, flexing diaphragms or mechanical bearings, and flows above 12 L/min. Founded by Chief Technical Officer Daniel Timms, PhD, and led by CEO Jim Dillon with Chief Medical Officer William E. Cohn, MD, the company completed the first-in-human implantation at The Texas Heart Institute in July 2024 under an FDA Early Feasibility Study, received FDA Breakthrough Device Designation in May 2025, and was accepted into the FDA Total Product Life Cycle Advisory Program in August 2025. The TAH is an investigational device,
  limited by federal law to investigational use, and is not approved for commercial sale. BiVACOR is a medical hardware and clinical-research business - it publishes no developer program, public API, SDK, or machine-readable API contract.
image: https://bivacor.com/wp-content/uploads/2024/02/BIVACOR_Logo-300x64.jpg
layout: provider
modified: '2026-08-07'
name: BiVACOR
nav: Providers
network: true
overview: 'BiVACOR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Cardiology, and Heart Failure.


  BiVACOR''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 12.1
      score: 5.5
      weight: 0.15
    base: 6.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.66
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 5.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bivacor/bivacor-2026-08-07T162559.png
security:
- kind: domain-security
  name: BiVACOR Domain Security
  slug: bivacor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bivacor
tags:
- Company
- Medical Devices
- Healthcare
- Cardiology
- Heart Failure
- Total Artificial Heart
- Mechanical Circulatory Support
- Medical Technology
- Clinical Trials
website: https://bivacor.com/
---
