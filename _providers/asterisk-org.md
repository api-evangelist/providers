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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Asterisk provides telephony APIs including the Asterisk REST Interface (ARI) and Asterisk Manager Interface (AMI) documented on the Asterisk documentation site.
  name: Asterisk API
  slug: asterisk-api
- description: 'Asterisk API as documented publicly: 47 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Asterisk API
  slug: asterisk-org-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/asterisk-org/capabilities/asterisk-org-capability-edges.yml
  title: Asterisk Business Capability Map
  type: CapabilityMap
  url: capabilities/asterisk-org-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/asterisk-org/rules/asterisk-org-rules.yml
  title: ''
  type: Spectral
  url: rules/asterisk-org-rules.yml
- group: design
  href: https://artifacts.apis.io/asterisk-org/json-ld/asterisk-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/asterisk-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/asterisk-org/vocabulary/asterisk-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/asterisk-org-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/asterisk-org/data-model/asterisk-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/asterisk-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/asterisk-org/conformance/asterisk-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asterisk-org-conformance.yml
- group: other
  href: https://artifacts.apis.io/asterisk-org/hosts/asterisk-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asterisk-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/asterisk-org/vendors/asterisk-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asterisk-org-vendors.yml
- group: build
  href: https://artifacts.apis.io/asterisk-org/packages/asterisk-org-packages.yml
  title: ''
  type: SDKs
  url: packages/asterisk-org-packages.yml
- group: build
  href: https://artifacts.apis.io/asterisk-org/packages/asterisk-org-packages.yml
  title: ''
  type: Packages
  url: packages/asterisk-org-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.asterisk.org/Getting-Started/Beginning-Asterisk/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/asterisk
- group: auth
  href: https://artifacts.apis.io/asterisk-org/security/asterisk-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asterisk-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.asterisk.org/
- group: docs
  title: ''
  type: Documentation
  url: https://www.asterisk.org/community/documentation/
- group: company
  title: ''
  type: Blog
  url: https://www.asterisk.org/blog/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.asterisk.org/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.asterisk.org/privacy/
coverage:
  checked: '2026-11-16'
  detail: Documentation pages are rendered via JavaScript, preventing machine-readable contract discovery.
  evidence:
  - status: 200
    url: https://docs.asterisk.org/Asterisk_20_Documentation/API_Documentation/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-15'
description: Asterisk is an open source communications framework sponsored by Sangoma, enabling developers to build voice, video, and messaging applications. It powers millions of installations worldwide, offering a flexible platform for PBX, VoIP gateways, IP phones, and custom telephony solutions. The community includes over 86,000 members across 170 countries, with extensive documentation, training, and support resources available through its website.
json_schemas:
- name: PostBridgesBridgeidRequest
  property_count: 1
  slug: asterisk-org-post-bridges-bridgeid-request
- name: PostBridgesBridgeidVariablesRequest
  property_count: 1
  slug: asterisk-org-post-bridges-bridgeid-variables-request
- name: PostBridgesRequest
  property_count: 1
  slug: asterisk-org-post-bridges-request
- name: PostEndpointsReferRequest
  property_count: 1
  slug: asterisk-org-post-endpoints-refer-request
- name: PostEventsUserEventnameRequest
  property_count: 1
  slug: asterisk-org-post-events-user-eventname-request
- name: PutAsteriskConfigDynamicConfigclassObjecttypeIdRequest
  property_count: 1
  slug: asterisk-org-put-asterisk-config-dynamic-configclass-objecttype-id-request
jsonld:
- class_count: 31
  name: Asterisk Org Context
  property_count: 10
  slug: asterisk-org-context
layout: provider
modified: '2026-11-15'
name: Asterisk
nav: Providers
network: true
overview: 'Asterisk is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Communications, Open Source, Telephony, VoIP, and Community.


  The Asterisk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Asterisk''s developer surface includes getting-started guide, documentation, engineering blog, and 15 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Asterisk API Rules
  rule_count: 39
  severity_counts:
    error: 31
    hint: 0
    info: 3
    warn: 5
  slug: asterisk-org-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 25.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.99
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 30.2
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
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
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asterisk-org/asterisk-org-2026-12-08T193108.png
security:
- kind: domain-security
  name: Asterisk Domain Security
  slug: asterisk-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: asterisk-org
tags:
- Communications
- Open Source
- Telephony
- VoIP
- Community
website: https://www.asterisk.org/
---
