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
  type: Blog
  url: https://picnichealth.com/blog
- group: auth
  href: https://artifacts.apis.io/allstripes/security/allstripes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allstripes-domain-security.yml
- group: company
  title: AllStripes (301 redirects to PicnicHealth)
  type: Website
  url: https://allstripes.com/
- group: company
  title: AllStripes (now PicnicHealth)
  type: LinkedIn
  url: https://www.linkedin.com/company/allstripes
- group: company
  title: AllStripes (filed under its founding name, RDMD)
  type: Crunchbase
  url: https://www.crunchbase.com/organization/rdmd
coverage:
  checked: '2026-08-06'
  detail: PicnicHealth acquired AllStripes on 2023-10-23 and retired the brand; allstripes.com and app.allstripes.com now blanket-301 every path — /openapi.json, /swagger.json, /api-docs, /llms.txt and every /.well-known/ probe alike — to the picnichealth.com homepage, and there is no allstripes GitHub organization or published package anywhere.
  evidence:
  - status: 301
    url: https://allstripes.com/openapi.json
  - status: 301
    url: https://allstripes.com/.well-known/agent-card.json
  - status: 301
    url: https://allstripes.com/llms.txt
  - status: 301
    url: https://app.allstripes.com/
  - status: 404
    url: https://github.com/allstripes
  - status: 404
    url: https://registry.npmjs.org/allstripes
  reason: defunct
  state: none
created: '2026-08-06'
description: AllStripes was a San Francisco healthcare technology company, founded in 2017 as RDMD by Nancy Yu and Onno Faber, that built a research platform dedicated to rare disease. It retrieved, digitized and de-identified patients' medical records into regulatory-ready real-world evidence for biopharma drug development, and paired that with a patient application through which families affected by conditions such as Batten disease, Hunter syndrome and sickle cell anemia could participate in treatment research from home. The company raised roughly $74M in venture funding, including a $50M Series B in August 2021 led by Lux Capital with JAZZ Venture Partners, Spark Capital, Medidata, McKesson Ventures and Maveron. PicnicHealth acquired AllStripes on October 23, 2023 and folded the platform into its own; the AllStripes brand has since been retired, and allstripes.com and app.allstripes.com now issue blanket 301 redirects to picnichealth.com. AllStripes never published a public developer
  portal, REST/OpenAPI contract, SDK, or webhook surface, and no such surface survives the acquisition.
layout: provider
modified: '2026-10-06'
name: AllStripes
nav: Providers
network: true
overview: 'AllStripes is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Rare Disease, Real-World Data, and Real-World Evidence.


  AllStripes'' developer surface includes engineering blog and 4 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 12.1
      score: 3.6
      weight: 0.15
    base: 4.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.65
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/allstripes/allstripes-2026-08-07T161233.png
security:
- kind: domain-security
  name: AllStripes Domain Security
  slug: allstripes-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: allstripes
tags:
- Company
- Health
- Rare Disease
- Real-World Data
- Real-World Evidence
- Life Sciences
- Clinical Research
- Medical Records
- Acquired
website: https://allstripes.com/
---
