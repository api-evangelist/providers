---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.hepcloud.net/v1
  baseurl_source: declared
  description: 'HepCloud API as documented publicly: 47 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: HepCloud API
  slug: hepcloud-net-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/hepcloud-net/capabilities/hepcloud-net-capability-edges.yml
  title: HepCloud Business Capability Map
  type: CapabilityMap
  url: capabilities/hepcloud-net-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/hepcloud-net/plans/hepcloud-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hepcloud-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hepcloud-net/rules/hepcloud-net-rules.yml
  title: ''
  type: Spectral
  url: rules/hepcloud-net-rules.yml
- group: design
  href: https://artifacts.apis.io/hepcloud-net/json-ld/hepcloud-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hepcloud-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/hepcloud-net/vocabulary/hepcloud-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hepcloud-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hepcloud-net/data-model/hepcloud-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hepcloud-net-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hepcloud-net/changelog/hepcloud-net-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hepcloud-net-changelog.yml
- group: auth
  href: https://artifacts.apis.io/hepcloud-net/authentication/hepcloud-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hepcloud-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/hepcloud-net/conformance/hepcloud-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hepcloud-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hepcloud-net/llms/hepcloud-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hepcloud-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/hepcloud-net/well-known/hepcloud-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hepcloud-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/hepcloud-net/hosts/hepcloud-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hepcloud-net-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://console.hepcloud.net/register
- group: auth
  href: https://artifacts.apis.io/hepcloud-net/security/hepcloud-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hepcloud-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hepcloud.net/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hepcloud.net/tr/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.hepcloud.net/tr/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.hepcloud.net/tr/ilk-sunucu/
- group: operate
  title: ''
  type: Support
  url: https://docs.hepcloud.net/tr/sorun-giderme/
- group: commercial
  title: ''
  type: Pricing
  url: https://hepcloud.net/ozellikler/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hepcloud.net/hizmet-sozlesmesi/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hepcloud.net/gizlilik-ve-kvkk/
coverage:
  checked: '2026-11-11'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI or other contract could be discovered.
  evidence:
  - status: 200
    url: https://docs.hepcloud.net/tr/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: HepCloud provides cloud server and managed PostgreSQL services hosted in Turkey. Users can provision cloud servers within minutes, with hourly billing, no contracts, and features like firewalls, SSH keys, static IPv4, and reverse DNS. The platform also offers an API compatible with hcloud and Terraform support, enabling automated infrastructure management. Documentation is available in Turkish, covering services, security, pricing, and support.
image: https://hepcloud.net/opengraph-image?e1f11351c7e255f0
json_schemas:
- name: GetImagesResponse
  property_count: 2
  slug: hepcloud-net-get-images-response
- name: PostFirewallsIdActionsApplyToResourcesRequest
  property_count: 1
  slug: hepcloud-net-post-firewalls-id-actions-apply-to-resources-request
- name: PostFirewallsIdActionsRemoveFromResourcesRequest
  property_count: 1
  slug: hepcloud-net-post-firewalls-id-actions-remove-from-resources-request
- name: PostFirewallsIdActionsSetRulesRequest
  property_count: 1
  slug: hepcloud-net-post-firewalls-id-actions-set-rules-request
- name: PostFirewallsRequest
  property_count: 1
  slug: hepcloud-net-post-firewalls-request
- name: PutFirewallsIdRequest
  property_count: 1
  slug: hepcloud-net-put-firewalls-id-request
jsonld:
- class_count: 13
  name: Hepcloud Net Context
  property_count: 3
  slug: hepcloud-net-context
layout: provider
modified: '2026-11-11'
name: HepCloud
nav: Providers
network: true
overview: 'HepCloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Hosting, PostgreSQL, and Turkish.


  The HepCloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HepCloud''s developer surface includes changelog, authentication, signup flow, documentation, API reference, getting-started guide, support, and 15 more developer resources.'
plans:
- name: HepCloud Plans Pricing
  plan_count: 1
  slug: hepcloud-net-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: HepCloud API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 2
  slug: hepcloud-net-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.03
      facet: regulatory
      mean: 15.1
      score: 15.3
      weight: 0.15
    base: 30.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.23
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 8.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 35.1
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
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
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: HepCloud Authentication
  slug: hepcloud-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: HepCloud Domain Security
  slug: hepcloud-net-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hepcloud-net
tags:
- Cloud
- Hosting
- PostgreSQL
- Turkish
website: https://hepcloud.net/
---
