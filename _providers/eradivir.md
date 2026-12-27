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
  href: https://artifacts.apis.io/eradivir/hosts/eradivir-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eradivir-hosts.yml
- group: auth
  href: https://artifacts.apis.io/eradivir/security/eradivir-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eradivir-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eradivir.com
- group: docs
  title: ''
  type: Documentation
  url: https://eradivir.com/platform/
- group: docs
  title: ''
  type: APIReference
  url: https://eradivir.com/platform/
- group: start
  title: ''
  type: GettingStarted
  url: https://eradivir.com/platform/
- group: operate
  title: ''
  type: Support
  url: https://eradivir.com/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://eradivir.com/news-2/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eradivir.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eradivir.com/privacy-notice/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eradivir/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/Eradivir
coverage:
  checked: '2026-12-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found on the API host.
  evidence:
  - status: 0
    url: https://api.eradivir.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Eradivir is a biopharmaceutical company focused on developing small‑molecule bispecific antigen‑targeting therapies that harness the immune system to clear diseased cells and viruses. Their platform, BAiT™ technology, enables rapid and selective destruction of infected or malignant cells, aiming to treat a range of diseases including viral infections like influenza and various cancers. The company advances a pipeline of candidates such as EV25 for influenza, emphasizing innovative immune‑mediated approaches to address unmet medical needs.
layout: provider
modified: '2026-12-01'
name: Eradivir
nav: Providers
network: true
overview: 'Eradivir is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Small Molecule Therapeutics, Influenza Treatment, Antiviral Drugs, and Clinical Stage.


  Eradivir''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 7 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Eradivir Domain Security
  slug: eradivir-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eradivir
tags:
- Biotechnology
- Small Molecule Therapeutics
- Influenza Treatment
- Antiviral Drugs
- Clinical Stage
website: https://eradivir.com
---
