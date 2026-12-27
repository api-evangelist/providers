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
- group: other
  href: https://artifacts.apis.io/pando-bioscience/hosts/pando-bioscience-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pando-bioscience-hosts.yml
- group: auth
  href: https://artifacts.apis.io/pando-bioscience/security/pando-bioscience-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pando-bioscience-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pando.bio/
- group: other
  title: ''
  type: Leadership
  url: https://www.pando.bio/team
- group: company
  title: ''
  type: Newsroom
  url: https://www.pando.bio/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pando.bio/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.pando.bio/contact-us
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pando-bioscience
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.pando.bio/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: pando.bio is a marketing site for AI-designed enzymes and custom services; its AI platform and Pando-DB sequence database are described as internal, the only contact route is a form and founders@pando.bio, and no developer docs, API host, GitHub org or machine-readable contract was found.
  evidence:
  - status: 200
    url: https://www.pando.bio/
  - status: 200
    url: https://www.pando.bio/database
  - status: 200
    url: https://www.pando.bio/ai-platform
  - status: 404
    url: https://www.pando.bio/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pando Bioscience is a Watertown, Massachusetts biotechnology company (Y Combinator backed) that uses generative AI and a droplet-based ultra-high-throughput wet-lab screening platform to design and engineer industrial-grade enzymes for pharmaceutical manufacturing and life science tools. It sells off-the-shelf Phi29-family polymerases (Saiyan-Phi29, PD-Phi29), runs custom biocatalysis and enzyme engineering programs, and maintains the proprietary Pando-DB protein sequence database. It publishes no public developer API, SDK or machine-readable contract; its AI platform and database are used internally.
image: https://www.pando.bio/opengraph-image?5ae384bb5520c54c
layout: provider
modified: '2026-12-23'
name: Pando Bioscience
nav: Providers
network: true
overview: Pando Bioscience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Enzyme Engineering, Artificial Intelligence, and Protein Design.
random_paper: 19
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 6.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.3
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pando Bioscience Domain Security
  slug: pando-bioscience-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pando-bioscience
tags:
- Company
- Biotechnology
- Enzyme Engineering
- Artificial Intelligence
- Protein Design
- Life Sciences
- Biocatalysis
website: https://www.pando.bio/
---
