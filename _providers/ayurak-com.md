---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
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
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: AriBot API provides threat modeling, compliance automation, and AI security analysis endpoints.
  name: AriBot API
  slug: aribot-api
- baseURL: https://api.aribot.ayurak.com
  baseurl_source: declared
  description: 'ayurak-com API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: ayurak-com API
  slug: ayurak-com-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/ayurak-com/capabilities/ayurak-com-capability-edges.yml
  title: ayurak-com Business Capability Map
  type: CapabilityMap
  url: capabilities/ayurak-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ayurak-com/mcp/ayurak-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/ayurak-com-hosted-mcp.yml
- group: design
  href: https://artifacts.apis.io/ayurak-com/rules/ayurak-com-rules.yml
  title: ''
  type: Spectral
  url: rules/ayurak-com-rules.yml
- group: design
  href: https://artifacts.apis.io/ayurak-com/json-ld/ayurak-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ayurak-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/ayurak-com/vocabulary/ayurak-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ayurak-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ayurak-com/data-model/ayurak-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ayurak-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/ayurak-com/cli/ayurak-com-cli.yml
  title: ''
  type: CLI
  url: cli/ayurak-com-cli.yml
- group: design
  href: https://artifacts.apis.io/ayurak-com/conformance/ayurak-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ayurak-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/ayurak-com/a2a/ayurak-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ayurak-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/ayurak-com/well-known/ayurak-com-aribot-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ayurak-com-aribot-security.txt
- group: agent
  href: https://artifacts.apis.io/ayurak-com/well-known/ayurak-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ayurak-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ayurak-com/hosts/ayurak-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ayurak-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/ayurak-com/packages/ayurak-com-packages.yml
  title: ''
  type: SDKs
  url: packages/ayurak-com-packages.yml
- group: build
  href: https://artifacts.apis.io/ayurak-com/packages/ayurak-com-packages.yml
  title: ''
  type: Packages
  url: packages/ayurak-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://ayurak.com/solutions/security
- group: auth
  href: https://artifacts.apis.io/ayurak-com/security/ayurak-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ayurak-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ayurak.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.ayurak.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.ayurak.com/
- group: company
  title: ''
  type: Blog
  url: https://ayurak.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ayurak.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ayurak.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ayurak.com/legal/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ayurak.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ayurak.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://developer.ayurak.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ayurak
- group: build
  title: ''
  type: Postman
  url: https://ayurak.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/ayurak-com/terms/ayurak-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ayurak-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ayurak-com/privacy/ayurak-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ayurak-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ayurak-com/eligibility/ayurak-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ayurak-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ayurak-com/ai-preferences/ayurak-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ayurak-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ayurak-com/data-license/ayurak-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ayurak-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: API specification endpoints require authentication credentials, returning 403 errors.
  evidence:
  - status: 403
    url: https://api.aribot.ayurak.com/swagger.json
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Ayurak AI delivers enterprise AI solutions that integrate advanced security, healthcare intelligence, and emergency response capabilities. Their platform offers products like Aribot for security monitoring, Journey for Health medical insights, and Save‑Lives emergency coordination, empowering organizations to protect assets, improve patient outcomes, and respond swiftly to crises.
image: https://ayurak.com/ayurak-logo.png
json_schemas:
- name: PostAribotApiV2ThreatModelingAnalyzeRequest
  property_count: 4
  slug: ayurak-com-post-aribot-api-v2-threat-modeling-analyze-request
- name: PostAribotApiV2ThreatModelingAnalyzeResponse
  property_count: 1
  slug: ayurak-com-post-aribot-api-v2-threat-modeling-analyze-response
- name: PostV2ThreatModelingAnalyzeRequest
  property_count: 1
  slug: ayurak-com-post-v2-threat-modeling-analyze-request
jsonld:
- class_count: 3
  name: Ayurak Com Context
  property_count: 5
  slug: ayurak-com-context
layout: provider
modified: '2026-10-29'
name: ayurak-com
nav: Providers
network: true
overview: 'ayurak-com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Security, Healthcare, and Emergency Response.


  The ayurak-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ayurak-com''s developer surface includes CLI, documentation, API reference, engineering blog, pricing, getting-started guide, support, and 26 more developer resources.'
plans:
- name: ayurak-com Plans Pricing
  plan_count: 0
  slug: ayurak-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: ayurak-com Rate Limits
  slug: ayurak-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: ayurak-com API Rules
  rule_count: 9
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 1
  slug: ayurak-com-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 12.1
      score: 20.1
      weight: 0.15
    base: 30.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.13
  coverage:
    artifact_dirs: 37
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 23.1
    developer_ergonomics: 27.9
    discoverability: 70.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ayurak-com/ayurak-com-2026-11-03T121454.png
security:
- kind: authentication
  name: ayurak-com Authentication
  slug: ayurak-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ayurak-com Domain Security
  slug: ayurak-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ayurak-com
tags:
- Company
- Artificial Intelligence
- Security
- Healthcare
- Emergency Response
- Technology
website: https://ayurak.com/
---
