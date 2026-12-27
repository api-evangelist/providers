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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/oncofiles-com/llms/oncofiles-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oncofiles-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/oncofiles-com/well-known/oncofiles-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oncofiles-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/oncofiles-com/hosts/oncofiles-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oncofiles-com-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/peter-fusek/oncofiles/releases
- group: auth
  href: https://artifacts.apis.io/oncofiles-com/security/oncofiles-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oncofiles-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oncofiles.com/
- group: docs
  title: ''
  type: Documentation
  url: https://oncofiles.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oncofiles.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oncofiles.com/privacy
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract found at known endpoints.
  evidence:
  - status: 0
    url: https://api.oncofiles.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Oncofiles is an open‑source MCP server that helps cancer patients, caregivers and anyone managing medical records keep their documents organized in their own Google Drive. It reads, OCRs and classifies records locally in the EU, attaches source information to each data point, and provides a searchable FHIR R4 interface. The service is free for up to 500 documents per patient and runs on a Slovakian server operated by Instarea s.r.o., with no lock‑in as all files remain in the user’s Drive.
image: https://oncofiles.com/og-image.png
layout: provider
modified: '2026-11-19'
name: Oncofiles
nav: Providers
network: true
overview: 'Oncofiles is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Open Source, Medical Records, and FHIR.


  Oncofiles'' developer surface includes changelog, documentation, and 7 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 12.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oncofiles Domain Security
  slug: oncofiles-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: oncofiles-com
tags:
- Company
- Health
- Open Source
- Medical Records
- FHIR
- Artificial Intelligence
website: https://oncofiles.com/
---
