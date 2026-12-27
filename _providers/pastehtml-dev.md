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
  band: agent-ready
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for creating and managing HTML pastes via https://pastehtml.dev/api. Allows anonymous POST to create a paste and returns a shareable link.
  name: PasteHTML API
  slug: pastehtml-api
- baseURL: https://pastehtml.dev
  baseurl_source: declared
  description: 'PasteHTML API as documented publicly: 6 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: PasteHTML API
  slug: pastehtml-dev-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/pastehtml-dev/rules/pastehtml-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/pastehtml-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/pastehtml-dev/json-ld/pastehtml-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pastehtml-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/pastehtml-dev/vocabulary/pastehtml-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pastehtml-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pastehtml-dev/data-model/pastehtml-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pastehtml-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/pastehtml-dev/conformance/pastehtml-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pastehtml-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pastehtml-dev/llms/pastehtml-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pastehtml-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/pastehtml-dev/well-known/pastehtml-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pastehtml-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/pastehtml-dev/hosts/pastehtml-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pastehtml-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/pastehtml-dev/vendors/pastehtml-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pastehtml-dev-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.pastehtml.dev/
- group: company
  title: ''
  type: Blog
  url: https://blog.pastehtml.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pastehtml.dev/
- group: auth
  href: https://artifacts.apis.io/pastehtml-dev/security/pastehtml-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pastehtml-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pastehtml.dev/
coverage:
  checked: '2026-11-20'
  detail: Documentation provides API usage examples but no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://docs.pastehtml.dev/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PasteHTML provides a simple web service that allows users to quickly share HTML files via private links. Users can upload an HTML file, receive a short URL, and optionally protect it with passwords, custom subdomains, or folders. The platform emphasizes speed and privacy, enabling developers and non‑technical users alike to share web snippets without hosting them themselves. Features include account management, versioned uploads, and easy integration via a straightforward HTTP interface.
image: https://pastehtml.dev/og-image.png
json_schemas:
- name: PostApiPastesRequest
  property_count: 2
  slug: pastehtml-dev-post-api-pastes-request
- name: PostApiPastesResponse
  property_count: 14
  slug: pastehtml-dev-post-api-pastes-response
jsonld:
- class_count: 2
  name: Pastehtml Dev Context
  property_count: 16
  slug: pastehtml-dev-context
layout: provider
modified: '2026-11-20'
name: PasteHTML
nav: Providers
network: true
overview: 'PasteHTML is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, HTML, Sharing, Web, and Developer Tools.


  The PasteHTML catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PasteHTML''s developer surface includes support, engineering blog, documentation, and 11 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: PasteHTML API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: pastehtml-dev-rules
score:
  band: emerging
  composite: 19.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 19.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.34
  coverage:
    artifact_dirs: 17
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: PasteHTML Domain Security
  slug: pastehtml-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: pastehtml-dev
tags:
- Company
- HTML
- Sharing
- Web
- Developer Tools
website: https://pastehtml.dev/
---
