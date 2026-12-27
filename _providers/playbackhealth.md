---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Playback Health Agentic Access
  operation_count: 10
  slug: playbackhealth-agentic-access
  summary_line: 10 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.public.playbackhealth.com/v1
  baseurl_source: declared
  description: The Authorize API from Playback Health, for authorize.
  name: Playback Health Authorize API
  slug: playbackhealth-authorize-api
- baseURL: https://api.public.playbackhealth.com/v1
  baseurl_source: declared
  description: The Notes API from Playback Health, for notes.
  name: Playback Health Notes API
  slug: playbackhealth-notes-api
- baseURL: https://api.public.playbackhealth.com/v1
  baseurl_source: declared
  description: The Transcriptions API from Playback Health, for transcriptions.
  name: Playback Health Transcriptions API
  slug: playbackhealth-transcriptions-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/playbackhealth/agentic-access/playbackhealth-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/playbackhealth-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/playbackhealth/rules/playbackhealth-rules.yml
  title: ''
  type: Spectral
  url: rules/playbackhealth-rules.yml
- group: design
  href: https://artifacts.apis.io/playbackhealth/json-ld/playbackhealth-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/playbackhealth-context.jsonld
- group: design
  href: https://artifacts.apis.io/playbackhealth/vocabulary/playbackhealth-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/playbackhealth-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/playbackhealth/data-model/playbackhealth-data-model.yml
  title: ''
  type: DataModel
  url: data-model/playbackhealth-data-model.yml
- group: design
  href: https://artifacts.apis.io/playbackhealth/conventions/playbackhealth-conventions.yml
  title: ''
  type: Conventions
  url: conventions/playbackhealth-conventions.yml
- group: auth
  href: https://artifacts.apis.io/playbackhealth/authentication/playbackhealth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/playbackhealth-authentication.yml
- group: design
  href: https://artifacts.apis.io/playbackhealth/lifecycle/playbackhealth-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/playbackhealth-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/playbackhealth/errors/playbackhealth-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/playbackhealth-problem-types.yml
- group: design
  href: https://artifacts.apis.io/playbackhealth/conformance/playbackhealth-conformance.yml
  title: ''
  type: Conformance
  url: conformance/playbackhealth-conformance.yml
- group: other
  href: https://artifacts.apis.io/playbackhealth/overlays/playbackhealth-notes-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/playbackhealth-notes-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/playbackhealth/llms/playbackhealth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/playbackhealth-llms.txt
- group: other
  href: https://artifacts.apis.io/playbackhealth/hosts/playbackhealth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/playbackhealth-hosts.yml
- group: other
  href: https://artifacts.apis.io/playbackhealth/vendors/playbackhealth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/playbackhealth-vendors.yml
- group: auth
  href: https://artifacts.apis.io/playbackhealth/security/playbackhealth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playbackhealth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://playbackhealth.com
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.playbackhealth.com
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.playbackhealth.com/openapi
- group: agent
  title: ''
  type: LLMsTxt
  url: https://apidocs.playbackhealth.com/llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://playbackhealth.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://playbackhealth.com/privacy-policy
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://playbackhealth.com/service-level-agreement
- group: company
  title: ''
  type: About
  url: https://playbackhealth.com/about-us
created: '2026-12-19'
description: Playback Health builds a treatment adoption platform that makes a clinician's care instructions replayable and shareable, helping patients understand their care and act after the visit. Its platform pairs Playback Engage (patient-facing care instructions) with Playback Pro (ambient AI clinical documentation). The Playback Health Notes API lets partners create clinical notes, upload visit audio, retrieve transcriptions and billing codes, and finish notes, using client-credential bearer tokens issued on request through support.
image: https://playbackhealth.com/playback-og.png
json_schemas:
- name: NotesList
  property_count: 3
  slug: playbackhealth-notes-list
- name: TranscriptionList
  property_count: 3
  slug: playbackhealth-transcription-list
- name: Transcription
  property_count: 3
  slug: playbackhealth-transcription
jsonld:
- class_count: 6
  name: Playbackhealth Context
  property_count: 11
  slug: playbackhealth-context
layout: provider
modified: '2026-12-24'
name: Playback Health
nav: Providers
network: true
overview: 'Playback Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authorize API, Notes API, and Transcriptions API. Tagged areas include Company, Healthcare, Clinical Documentation, Ambient AI, and Transcription.


  The Playback Health catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Playback Health''s developer surface includes authentication, documentation, API reference, and 20 more developer resources.'
plans:
- name: Playback Health Plans Pricing
  plan_count: 0
  slug: playbackhealth-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Playback Health Rate Limits
  slug: playbackhealth-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Playback Health API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: playbackhealth-rules
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.35
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 75.6
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Playback Health Authentication
  slug: playbackhealth-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Playback Health Domain Security
  slug: playbackhealth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: playbackhealth
tags:
- Company
- Healthcare
- Clinical Documentation
- Ambient AI
- Transcription
- Patient Engagement
website: https://playbackhealth.com
---
