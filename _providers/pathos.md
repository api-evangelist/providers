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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.pathos.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pathos.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.pathos.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pathos.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pathos-inc
- group: agent
  href: https://artifacts.apis.io/pathos/llms/pathos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pathos-llms.txt
- group: other
  href: https://artifacts.apis.io/pathos/well-known/pathos-content-signal.yml
  title: ''
  type: ContentSignal
  url: well-known/pathos-content-signal.yml
- group: auth
  href: https://artifacts.apis.io/pathos/security/pathos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathos-domain-security.yml
- group: other
  href: https://artifacts.apis.io/pathos/privacy/pathos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pathos-privacy-policy.yml
coverage:
  checked: '2026-08-04'
  detail: Pathos AI is a clinical-stage oncology biotech whose PathOS platform is run by its own Sprint pods and licensed through pharma partnership deals, not exposed to third parties — the entire nine-page site (platform, pipeline, partners, partner-with-us) offers a contact form and no developer surface at all, and api./developer./docs.pathos.com do not resolve.
  evidence:
  - status: 404
    url: https://www.pathos.com/developers
  - status: 404
    url: https://www.pathos.com/openapi.json
  - status: 404
    url: https://www.pathos.com/.well-known/agent-card.json
  - status: 200
    url: https://www.pathos.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-08-04'
description: Pathos (Pathos AI, Inc.) is an AI-enabled, clinical-stage biotechnology company founded in 2022 by Eric Lefkofsky and Ryan Fukushima that applies artificial intelligence and large-scale multimodal patient data to oncology drug development. Its PathOS platform is organized around three engines — Scout (AI asset selection that matches an investigational therapy to the patient subgroup most likely to respond), Sprint (small autonomous clinical-execution pods that design and run biomarker-driven trials), and Foundry (the oncology foundation model built in partnership with Tempus and AstraZeneca) — trained against a stated corpus of more than 200 petabytes of multimodal clinical, molecular and imaging data linked to patient outcomes. The company raised a $365M Series D in May 2025 at roughly a $1.6B valuation, completed the acquisition of Rain Oncology, and is advancing a precision-oncology pipeline that includes a CBP/p300 inhibitor and a brain-penetrant PRMT5 inhibitor. Pathos
  sells partnership and co-development to pharma and biotech; it publishes no public developer program, API, SDK or machine-readable specification.
image: https://lirp.cdn-website.com/8e545b68/dms3rep/multi/opt/pathos-open_graph-97b7336f-1920w.jpg
layout: provider
modified: '2026-08-04'
name: Pathos
nav: Providers
network: true
overview: 'Pathos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Biotechnology, and Oncology.


  Pathos'' developer surface includes engineering blog, support, and 7 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 10.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.12
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 9.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pathos/pathos-2026-08-07T191548.png
security:
- kind: domain-security
  name: Pathos Domain Security
  slug: pathos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pathos
tags:
- Company
- Artificial Intelligence
- Healthcare
- Biotechnology
- Oncology
- Drug Development
- Clinical Trials
- Precision Medicine
- Life Sciences
website: https://www.pathos.com/
---
