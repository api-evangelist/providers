---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 2
apis:
- description: Developer portal for Voibe providing API documentation and reference.
  name: Voibe API
  slug: voibe-api
- baseURL: https://api.getvoibe.com
  baseurl_source: declared
  description: 'Voibe API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Voibe API
  slug: getvoibe-com-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/getvoibe-com/capabilities/getvoibe-com-capability-edges.yml
  title: Voibe Business Capability Map
  type: CapabilityMap
  url: capabilities/getvoibe-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/getvoibe-com/plans/getvoibe-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getvoibe-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getvoibe-com/rules/getvoibe-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getvoibe-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getvoibe-com/json-ld/getvoibe-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getvoibe-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getvoibe-com/vocabulary/getvoibe-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getvoibe-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getvoibe-com/data-model/getvoibe-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getvoibe-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.getvoibe.com/security/
- group: design
  href: https://artifacts.apis.io/getvoibe-com/conformance/getvoibe-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getvoibe-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getvoibe-com/llms/getvoibe-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getvoibe-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getvoibe-com/well-known/getvoibe-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getvoibe-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getvoibe-com/hosts/getvoibe-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getvoibe-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getvoibe-com/vendors/getvoibe-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getvoibe-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getvoibe.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://www.getvoibe.com/help/
- group: auth
  title: ''
  type: Security
  url: https://www.getvoibe.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getvoibe.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getvoibe.com/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.getvoibe.com/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://www.getvoibe.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.getvoibe.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getvoibe
- group: auth
  href: https://artifacts.apis.io/getvoibe-com/security/getvoibe-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getvoibe-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getvoibe-com/security/getvoibe-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getvoibe-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getvoibe-com/security/getvoibe-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getvoibe-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getvoibe.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.getvoibe.com/mcp
  - status: 200
    url: https://getvoibe.com/
  reason: partner-login
  state: gated
created: '2026-11-10'
description: Voice (formerly Voibe) provides private AI-powered dictation and meeting notes for Teams, targeting legal, healthcare, and finance sectors. Their platform uses open‑source models, guarantees zero data retention, and never trains on customer data, emphasizing security and compliance. The service offers real‑time transcription, speaker identification, and searchable archives, aiming to improve productivity while protecting sensitive information.
image: https://www.getvoibe.com/images/og-share.png
json_schemas:
- name: GetTranscriptsJobidResponse
  property_count: 18
  slug: getvoibe-com-get-transcripts-jobid-response
- name: GetTranscriptsResponse
  property_count: 1
  slug: getvoibe-com-get-transcripts-response
- name: GetV1TranscriptsJobidResponse
  property_count: 15
  slug: getvoibe-com-get-v1-transcripts-jobid-response
- name: GetV1TranscriptsResponse
  property_count: 4
  slug: getvoibe-com-get-v1-transcripts-response
- name: PostV1TranscriptsRequest
  property_count: 3
  slug: getvoibe-com-post-v1-transcripts-request
- name: PostV1TranscriptsResponse
  property_count: 2
  slug: getvoibe-com-post-v1-transcripts-response
jsonld:
- class_count: 7
  name: Getvoibe Com Context
  property_count: 22
  slug: getvoibe-com-context
layout: provider
modified: '2026-11-10'
name: Voibe
nav: Providers
network: true
overview: 'Voibe is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Dictation, Meeting Notes, Privacy, and Team.


  The Voibe catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Voibe''s developer surface includes support, pricing, changelog, engineering blog, documentation, and 20 more developer resources.'
plans:
- name: Voibe Plans Pricing
  plan_count: 7
  slug: getvoibe-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Voibe API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: getvoibe-com-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    base: 36.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.58
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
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
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getvoibe-com/getvoibe-com-2026-12-08T212242.png
security:
- kind: domain-security
  name: Voibe Domain Security
  slug: getvoibe-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Voibe Vulnerability Disclosure
  slug: getvoibe-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Voibe Trust Center
  slug: getvoibe-com-trust-center
  summary_line: GDPR
slug: getvoibe-com
tags:
- Artificial Intelligence
- Dictation
- Meeting Notes
- Privacy
- Team
website: https://getvoibe.com/
---
