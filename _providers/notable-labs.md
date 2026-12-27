---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
artifact_total: 0
common:
- group: other
  href: https://artifacts.apis.io/notable-labs/hosts/notable-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/notable-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/notable-labs/packages/notable-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/notable-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/notable-labs/packages/notable-labs-packages.yml
  title: ''
  type: Packages
  url: packages/notable-labs-packages.yml
- group: company
  title: ''
  type: Website
  url: http://notablelabs.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NotableLabs
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/notablelabs
coverage:
  checked: '2026-12-25'
  detail: Notable Labs is a clinical-stage therapeutics company; it ships internal laboratory and precision-medicine software but publishes no developer program, no API documentation host, and no machine-readable contract (OpenAPI/AsyncAPI/GraphQL/gRPC/WSDL/MCP). The provider's own notablelabs.com has no DNS A record at probe time (dig returned nothing for apex, www, and api.) though the domain is ACTIVE registered via Tucows until 2028-02-09, and the NotableLabs GitHub org carries only two non-fork repos (autoprotocol-ruby, okta-github-actions) that are 5-10 years stale and are not provider APIs.
  evidence:
  - status: 0
    url: https://notablelabs.com/
  - status: 0
    url: https://api.notablelabs.com/
  - status: 200
    url: https://github.com/NotableLabs
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Notable Labs is a clinical-stage platform therapeutic company developing predictive precision medicines for cancer, with a focus on blood cancers. Founded in 2014 and part of Y Combinator's Winter 2015 batch, Notable's predictive precision medicine platform screens a patient's own cancer cells against combinations of FDA-approved drugs to identify responders and inform treatment selection for relapsed and refractory patients. The company is headquartered in Foster City, California, and its work spans a highly automated laboratory, custom software, and clinical and pharmaceutical partnerships.
image: https://avatars.githubusercontent.com/u/11000448?s=280&v=4
layout: provider
modified: '2026-12-25'
name: Notable Labs
nav: Providers
network: true
overview: Notable Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Drug Discovery, Oncology, Precision Medicine, and Blood Cancer.
random_paper: 4
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.82
      facet: regulatory
      mean: 12.1
      score: 0.0
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.03
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: notable-labs
tags:
- Biotechnology
- Drug Discovery
- Oncology
- Precision Medicine
- Blood Cancer
- Clinical Stage Therapeutics
- Life Sciences
- Y Combinator
website: http://notablelabs.com
---
