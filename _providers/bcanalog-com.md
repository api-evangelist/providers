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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Blue Cheetah API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Blue Cheetah API
  slug: bcanalog-com-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/bcanalog-com/capabilities/bcanalog-com-capability-edges.yml
  title: Blue Cheetah Business Capability Map
  type: CapabilityMap
  url: capabilities/bcanalog-com-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bcanalog-com/vendors/bcanalog-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bcanalog-com-vendors.yml
- group: design
  href: https://artifacts.apis.io/bcanalog-com/rules/bcanalog-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bcanalog-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bcanalog-com/json-ld/bcanalog-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bcanalog-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/bcanalog-com/vocabulary/bcanalog-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bcanalog-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bcanalog-com/data-model/bcanalog-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bcanalog-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/bcanalog-com/conformance/bcanalog-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bcanalog-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bcanalog-com/llms/bcanalog-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bcanalog-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bcanalog-com/hosts/bcanalog-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bcanalog-com-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tenstorrent
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tenstorrent.com/getting-started/README.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tenstorrent.com/
- group: auth
  href: https://artifacts.apis.io/bcanalog-com/security/bcanalog-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bcanalog-com-domain-security.yml
coverage:
  checked: '2026-12-10'
  detail: The provider's documentation is hosted at docs.tenstorrent.com and is delivered as a JavaScript‑rendered site, preventing machine‑readable extraction of an OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.tenstorrent.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-10'
description: Blue Cheetah is a technology company focused on providing advanced analog signal processing solutions for industrial and consumer applications. Their portfolio includes high‑performance data converters, custom ASICs, and development kits designed to accelerate time‑to‑market for engineers. The firm emphasizes open hardware collaboration, extensive documentation, and support for integration with major AI and edge‑computing platforms.
image: https://cdn.sanity.io/images/jpb4ed5r/production/0371a1126c50e25007dfe0506466198935314c51-1200x630.jpg
json_schemas:
- name: PostV1ChatCompletionsRequest
  property_count: 3
  slug: bcanalog-com-post-v1-chat-completions-request
- name: PostV1VideosGenerationsRequest
  property_count: 1
  slug: bcanalog-com-post-v1-videos-generations-request
jsonld:
- class_count: 2
  name: Bcanalog Com Context
  property_count: 4
  slug: bcanalog-com-context
layout: provider
modified: '2026-12-10'
name: Blue Cheetah
nav: Providers
network: true
overview: 'Blue Cheetah is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analog, Signal Processing, Data Converters, and ASIC.


  The Blue Cheetah catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Blue Cheetah''s developer surface includes getting-started guide, documentation, and 11 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Blue Cheetah API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: bcanalog-com-rules
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 15.1
      score: 9.1
      weight: 0.15
    base: 19.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.57
  coverage:
    artifact_dirs: 17
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.7
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 17.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blue Cheetah Domain Security
  slug: bcanalog-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bcanalog-com
tags:
- Company
- Analog
- Signal Processing
- Data Converters
- ASIC
---
