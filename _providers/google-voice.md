---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Google Voice Agentic Access
  operation_count: 3
  slug: google-voice-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://admin.googleapis.com
  baseurl_source: declared
  description: Manage Google Voice locations
  name: Google Voice Locations API
  slug: google-voice-locations-api
- baseURL: https://admin.googleapis.com
  baseurl_source: declared
  description: Manage Google Voice user assignments
  name: Google Voice Users API
  slug: google-voice-users-api
artifact_total: 18
collections:
- collection_type: postman
  name: Google Voice Locations API
  slug: postman-google-voice-locations-api
- collection_type: postman
  name: Google Voice Locations Users API
  slug: postman-google-voice-users-api
- collection_type: open
  name: Google Voice Locations API
  slug: open-google-voice-locations-api
- collection_type: open
  name: Google Voice Locations Users API
  slug: open-google-voice-users-api
- collection_type: open
  name: Google Voice API
  slug: open-openapi
common:
- group: design
  href: https://artifacts.apis.io/google-voice/conventions/google-voice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-voice-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-voice/lifecycle/google-voice-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/google-voice-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/google-voice/packages/google-voice-packages.yml
  title: ''
  type: SDKs
  url: packages/google-voice-packages.yml
- group: build
  href: https://artifacts.apis.io/google-voice/packages/google-voice-packages.yml
  title: ''
  type: Packages
  url: packages/google-voice-packages.yml
- group: design
  href: https://artifacts.apis.io/google-voice/rules/google-voice-rules.yml
  title: ''
  type: Spectral
  url: rules/google-voice-rules.yml
- group: design
  href: https://artifacts.apis.io/google-voice/rules/google-voice-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-voice-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-voice/json-ld/google-voice-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-voice-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-voice/vocabulary/google-voice-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-voice-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-voice/data-model/google-voice-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-voice-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-voice/errors/google-voice-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-voice-error-codes.yml
- group: design
  href: https://artifacts.apis.io/google-voice/conformance/google-voice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-voice-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-voice/overlays/google-voice-users-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-voice-users-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/google-voice/llms/google-voice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-voice-llms.txt
- group: agent
  href: https://artifacts.apis.io/google-voice/well-known/google-voice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-voice-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-voice/hosts/google-voice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-voice-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-voice/integrations/google-voice-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-voice-integration-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S556671407:1794453677675221
- group: commercial
  href: https://artifacts.apis.io/google-voice/plans/google-voice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-voice-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-voice/rate-limits/google-voice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-voice-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-voice/finops/google-voice-finops.yml
  title: ''
  type: FinOps
  url: finops/google-voice-finops.yml
- group: company
  title: ''
  type: Website
  url: https://voice.google.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.google.com/workspace/admin/directory/reference/rest
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/googleworkspace
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/google-voice/overview
- group: agent
  href: https://artifacts.apis.io/google-voice/agentic-access/google-voice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-voice-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-voice/security/google-voice-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-voice-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-voice/security/google-voice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-voice-domain-security.yml
- group: start
  title: ''
  type: Portal
  url: https://workspace.google.com/products/voice/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.google.com/voice/answer/115061
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/workspace/admin/directory/v1/guides
- group: auth
  title: ''
  type: Authentication
  url: https://developers.google.com/workspace/guides/auth-overview
- group: commercial
  title: ''
  type: Pricing
  url: https://workspace.google.com/products/voice/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policies.google.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloud.google.com/
- group: operate
  title: ''
  type: Support
  url: https://support.google.com/voice
- group: build
  title: ''
  type: Integrations
  url: https://workspace.google.com/integrations/
- group: company
  title: ''
  type: Blog
  url: https://workspaceupdates.googleblog.com/feeds/posts/default?alt=rss
- group: commercial
  href: https://artifacts.apis.io/google-voice/terms/google-voice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/google-voice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/google-voice/privacy/google-voice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/google-voice-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/google-voice/eligibility/google-voice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/google-voice-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/google-voice/ai-preferences/google-voice-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/google-voice-ai-preferences.yml
created: '2026-03-13'
description: Google Voice is a telecommunications service by Google that provides call forwarding, voicemail, text messaging, and voice calling for personal and Google Workspace business accounts. While Google Voice does not offer an official standalone REST API, voice services can be managed programmatically through the Google Workspace Admin SDK for provisioning users, assigning numbers, and managing locations. Google Voice integrates with Google Workspace for enterprise telephony management.
finops:
- has_sources: true
  method: derived
  name: Google Voice Finops
  primary_unit: seat
  service_category: ''
  slug: google-voice-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-voice.png
json_schemas:
- name: Google Voice API Schema
  property_count: 0
  slug: google-voice
jsonld:
- class_count: 4
  name: Google Voice Context
  property_count: 15
  slug: google-voice-context
- class_count: 0
  name: Google Voice Context
  property_count: 9
  slug: google-voice
layout: provider
modified: '2026-11-11'
name: Google Voice
nav: Providers
network: true
overview: 'Google Voice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Locations API and Users API. Tagged areas include Google Voice, Messaging, Phone, Telecommunications, and Voice.


  The Google Voice catalog on APIs.io includes 2 JSON-LD contexts and 2 Spectral governance rulesets.


  Google Voice''s developer surface includes sandbox, API reference, developer portal, getting-started guide, documentation, authentication, pricing, and 37 more developer resources.'
plans:
- name: Google Voice Plans Pricing
  plan_count: 6
  slug: google-voice-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 3
  name: Google Voice Rate Limits
  slug: google-voice-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Google Voice — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: google-voice-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Google Voice API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: google-voice-rules
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 20.4
      score: 27.5
      weight: 0.15
    base: 59.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.72
  coverage:
    artifact_dirs: 38
    catalog_earned: 83.2
    catalog_earned_first_party: 24.0
    catalog_gap: 31.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 60.6
    developer_ergonomics: 54.7
    discoverability: 73.2
    operational_transparency: 57.1
  previous_composite: 60.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/google-voice/google-voice-2026-06-20T182246.png
security:
- kind: domain-security
  name: Google Voice Domain Security
  slug: google-voice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Voice Vulnerability Disclosure
  slug: google-voice-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-voice
tags:
- Google Voice
- Messaging
- Phone
- Telecommunications
- Voice
- Voicemail
- VoIP
website: https://voice.google.com/
---
