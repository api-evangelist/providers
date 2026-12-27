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
- description: SessionM provides a loyalty and CDP platform with APIs documented at the developer center.
  name: SessionM API
  slug: sessionm-api-2
- description: SessionM API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: SessionM API
  slug: sessionm-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/sessionm/vendors/sessionm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sessionm-vendors.yml
- group: design
  href: https://artifacts.apis.io/sessionm/rules/sessionm-rules.yml
  title: ''
  type: Spectral
  url: rules/sessionm-rules.yml
- group: design
  href: https://artifacts.apis.io/sessionm/json-ld/sessionm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sessionm-context.jsonld
- group: design
  href: https://artifacts.apis.io/sessionm/vocabulary/sessionm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sessionm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sessionm/data-model/sessionm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sessionm-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sessionm/changelog/sessionm-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sessionm-changelog.yml
- group: design
  href: https://artifacts.apis.io/sessionm/conformance/sessionm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sessionm-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sessionm/llms/sessionm-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sessionm-llms.txt
- group: agent
  href: https://artifacts.apis.io/sessionm/well-known/sessionm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sessionm-well-known.yml
- group: other
  href: https://artifacts.apis.io/sessionm/hosts/sessionm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sessionm-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sessionm.com/release-notes/overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sessionm.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sessionm
- group: auth
  href: https://artifacts.apis.io/sessionm/security/sessionm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sessionm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sessionm.com
coverage:
  checked: '2026-12-17'
  detail: Documentation is served as a JavaScript‑rendered single‑page app, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.sessionm.com/developer/sessionm-developer-center
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-17'
description: SessionM is a New‑Age Loyalty Marketing Platform that unifies customer data, powers personalized engagement, and drives measurable loyalty for enterprises. As part of Capillary Technologies, SessionM offers an enterprise‑grade loyalty and CDP platform, enabling brands to create tailored experiences, manage rewards, and gain insights through a robust data platform. The service supports integration across channels, providing tools for marketers to build and scale loyalty programs, with a focus on data‑driven personalization and measurable outcomes.
image: https://www.capillarytech.com/wp-content/uploads/2026/04/logo-1536x230.webp
json_schemas:
- name: PostPrivV1AppsApikeyExternalUsersExternalidOffersOfferidOrde2
  property_count: 19
  slug: sessionm-post-priv-v1-apps-apikey-external-users-externalid-offers-offerid-orde2
- name: PostPrivV1AppsApikeyUsersUseridOffersOfferidOrdersRequest
  property_count: 12
  slug: sessionm-post-priv-v1-apps-apikey-users-userid-offers-offerid-orders-request
- name: PostPrivV1AppsApikeyUsersUseridOffersOfferidOrdersResponse
  property_count: 19
  slug: sessionm-post-priv-v1-apps-apikey-users-userid-offers-offerid-orders-response
- name: PostPrivV2AppsApikeyExternalUsersExternalidCampaignsAdcampai2
  property_count: 9
  slug: sessionm-post-priv-v2-apps-apikey-external-users-externalid-campaigns-adcampai2
- name: PostPrivV2AppsApikeyExternalUsersExternalidExternalCampaigns2
  property_count: 9
  slug: sessionm-post-priv-v2-apps-apikey-external-users-externalid-external-campaigns2
- name: PostPrivV2AppsApikeyUsersUseridExternalCampaignsPermalinkPer2
  property_count: 9
  slug: sessionm-post-priv-v2-apps-apikey-users-userid-external-campaigns-permalink-per2
jsonld:
- class_count: 45
  name: Sessionm Context
  property_count: 41
  slug: sessionm-context
layout: provider
modified: '2026-12-17'
name: SessionM
nav: Providers
network: true
overview: 'SessionM is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Loyalty, Marketing, CDP, and Enterprise.


  The SessionM catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SessionM''s developer surface includes changelog, documentation, and 13 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: SessionM API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: sessionm-rules
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 20.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.39
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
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
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SessionM Domain Security
  slug: sessionm-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sessionm
tags:
- Company
- Loyalty
- Marketing
- CDP
- Enterprise
website: https://www.sessionm.com
---
