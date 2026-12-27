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
  href: https://artifacts.apis.io/ansun-biopharma/security/ansun-biopharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ansun-biopharma-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ansun-biopharma/llms/ansun-biopharma-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ansun-biopharma-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.ansunbiopharma.com/
- group: company
  title: ''
  type: Blog
  url: https://www.ansunbiopharma.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.ansunbiopharma.com/feed/
- group: company
  title: ''
  type: About
  url: https://www.ansunbiopharma.com/about/who-we-are/
- group: operate
  title: ''
  type: Contact
  url: https://www.ansunbiopharma.com/contact/
- group: company
  title: ''
  type: Careers
  url: https://www.ansunbiopharma.com/careers/career-opportunities/
- group: company
  title: ''
  type: Investors
  url: https://www.ansunbiopharma.com/investors/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/ansun-biopharma_stock/
coverage:
  checked: '2026-08-06'
  detail: Ansun Biopharma is a 25-person clinical-stage drug developer whose entire public site is a 24-page WordPress brochure about the DAS181 sialidase pipeline — there is no developer section, and every spec and .well-known path probed on ansunbiopharma.com returned 404 while api. and developer. subdomains do not resolve.
  evidence:
  - status: 404
    url: https://www.ansunbiopharma.com/developers
  - status: 404
    url: https://www.ansunbiopharma.com/openapi.json
  - status: 404
    url: https://www.ansunbiopharma.com/.well-known/agent-card.json
  - status: 200
    url: https://www.ansunbiopharma.com/sitemap.xml
  reason: not-a-software-company
  state: none
created: '2026-08-06'
description: 'Ansun Biopharma is a privately held, clinical-stage biopharmaceutical company headquartered in the Sorrento Valley district of San Diego, California, founded in 2003 by virologists and molecular biologists and led by CEO Dr. Nancy Chang. Rather than targeting viruses directly, Ansun develops host-directed immuno-biologic therapies built on a recombinant sialidase platform. Its lead candidate, DAS181 (Ansun-181), is a multi-function sialidase fusion protein that removes the sialic acid receptors respiratory viruses use to enter host cells, and has been studied in parainfluenza virus (PIV), severe influenza, human metapneumovirus and COVID-19 in immunocompromised and hospitalized patients. The company also advances earlier-stage programs in oncology and autoimmune disease from the same sialidase platform. Ansun is a drug developer, not a software vendor: it publishes a corporate WordPress site covering its pipeline, research and technologies, publications, intellectual property,
  investors, news and careers, and exposes no public API, SDK, developer portal or machine-readable specification.'
image: https://www.ansunbiopharma.com/wp-content/uploads/2020/06/ansun-bio-logo-3.png
layout: provider
modified: '2026-08-06'
name: Ansun Biopharma
nav: Providers
network: true
overview: 'Ansun Biopharma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Biopharmaceutical, Life Sciences, and Clinical Trials.


  Ansun Biopharma''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 21
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.46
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.5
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
screenshot: https://apis.io/screenshots/ansun-biopharma/ansun-biopharma-2026-08-07T161422.png
security:
- kind: domain-security
  name: Ansun Biopharma Domain Security
  slug: ansun-biopharma-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ansun-biopharma
tags:
- Company
- Biotechnology
- Biopharmaceutical
- Life Sciences
- Clinical Trials
- Antivirals
- Health
- Drug Development
- San Diego
website: https://www.ansunbiopharma.com/
---
