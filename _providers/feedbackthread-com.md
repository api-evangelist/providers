---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: derived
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.feedbackthread.com
  baseurl_source: declared
  description: 'FeedbackThread API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: FeedbackThread API
  slug: feedbackthread-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Feedbackthread Com Webhooks
  slug: feedbackthread-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/feedbackthread-com/capabilities/feedbackthread-com-capability-edges.yml
  title: FeedbackThread Business Capability Map
  type: CapabilityMap
  url: capabilities/feedbackthread-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/feedbackthread-com/rules/feedbackthread-com-rules.yml
  title: ''
  type: Spectral
  url: rules/feedbackthread-com-rules.yml
- group: design
  href: https://artifacts.apis.io/feedbackthread-com/json-ld/feedbackthread-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/feedbackthread-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/feedbackthread-com/vocabulary/feedbackthread-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feedbackthread-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/feedbackthread-com/asyncapi/feedbackthread-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/feedbackthread-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/feedbackthread-com/data-model/feedbackthread-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feedbackthread-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/feedbackthread-com/conventions/feedbackthread-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/feedbackthread-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/feedbackthread-com/conventions/feedbackthread-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/feedbackthread-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/feedbackthread-com/authentication/feedbackthread-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feedbackthread-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/feedbackthread-com/conformance/feedbackthread-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feedbackthread-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feedbackthread-com/well-known/feedbackthread-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feedbackthread-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/feedbackthread-com/hosts/feedbackthread-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feedbackthread-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/feedbackthread-com/vendors/feedbackthread-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feedbackthread-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feedbackthread.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feedbackthread.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://feedbackthread.com/docs/
- group: auth
  href: https://artifacts.apis.io/feedbackthread-com/security/feedbackthread-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feedbackthread-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feedbackthread.com/
coverage:
  checked: '2026-11-07'
  detail: Documentation pages return HTML shells for typical OpenAPI URLs, no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://api.feedbackthread.com/openapi.json
  - status: 200
    url: https://api.feedbackthread.com/openapi.yaml
  - status: 200
    url: https://api.feedbackthread.com/api-docs
  - status: 200
    url: https://api.feedbackthread.com/docs
  - status: 200
    url: https://app.feedbackthread.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: FeedbackThread provides a platform for indie developers to collect and manage App Store and Google Play reviews, in‑app feature requests, and user feedback in one unified queue. Developers can triage, answer, and tie feedback to releases, helping prioritize improvements and keep users informed. The service offers a free tier and paid plans for growing indie teams.
image: https://feedbackthread.com/og.png
json_schemas:
- name: PatchProjectsSlugFeedbackIdRequest
  property_count: 4
  slug: feedbackthread-com-patch-projects-slug-feedback-id-request
- name: PatchV1ApiProjectsFocuslockFeedbackFdbk5319Request
  property_count: 2
  slug: feedbackthread-com-patch-v1-api-projects-focuslock-feedback-fdbk5319-request
- name: PostProjectsSlugFeedbackIdMergeRequest
  property_count: 1
  slug: feedbackthread-com-post-projects-slug-feedback-id-merge-request
- name: PostProjectsSlugFeedbackRequest
  property_count: 4
  slug: feedbackthread-com-post-projects-slug-feedback-request
- name: PostProjectsSlugReleasesIdPublishRequest
  property_count: 1
  slug: feedbackthread-com-post-projects-slug-releases-id-publish-request
- name: PostV1ApiProjectsFocuslockFeedbackRequest
  property_count: 4
  slug: feedbackthread-com-post-v1-api-projects-focuslock-feedback-request
jsonld:
- class_count: 6
  name: Feedbackthread Com Context
  property_count: 8
  slug: feedbackthread-com-context
layout: provider
modified: '2026-11-07'
name: FeedbackThread
nav: Providers
network: true
overview: 'FeedbackThread is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Feedback, Reviews, Indie Developers, and Software-as-a-Service.


  The FeedbackThread catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  FeedbackThread''s developer surface includes authentication, documentation, and 16 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: FeedbackThread API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 3
  slug: feedbackthread-com-rules
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 25.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.18
  coverage:
    artifact_dirs: 18
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 32.2
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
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
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FeedbackThread Authentication
  slug: feedbackthread-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FeedbackThread Domain Security
  slug: feedbackthread-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: feedbackthread-com
tags:
- Company
- Feedback
- Reviews
- Indie Developers
- Software-as-a-Service
website: https://feedbackthread.com/
---
