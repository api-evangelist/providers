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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    pagination_ratio: partial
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
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 26
  human_in_the_loop: 1
  name: Lumethic Agentic Access
  operation_count: 48
  slug: lumethic-com-agentic-access
  summary_line: 48 operations · 26 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lumethic.com
  baseurl_source: declared
  description: Create and manage long-lived API keys for programmatic access to the Lumethic API.
  name: Lumethic API Keys API
  slug: lumethic-com-api-keys-api
- baseURL: https://api.lumethic.com
  baseurl_source: declared
  description: List verified photos for sale, purchase licenses, and download originals. No public directory — share listings via direct link or email invite.
  name: Lumethic Marketplace API
  slug: lumethic-com-marketplace-api
- baseURL: https://api.lumethic.com
  baseurl_source: declared
  description: Public endpoints that do not require authentication.
  name: Lumethic Public Access API
  slug: lumethic-com-public-access-api
- baseURL: https://api.lumethic.com
  baseurl_source: declared
  description: The Requests API from Lumethic — 2 operation(s) for requests.
  name: Lumethic Requests API
  slug: lumethic-com-requests-api
- baseURL: https://api.lumethic.com
  baseurl_source: declared
  description: Account-level tag vocabulary. Attach tags to a verification via /v1/verifications/{id}/tags and filter the verification list with ?tags=.
  name: Lumethic Tags API
  slug: lumethic-com-tags-api
- baseURL: https://api.lumethic.com
  baseurl_source: declared
  description: Create, retrieve, and manage photo authenticity verifications. Upload RAW and JPEG pairs to verify authenticity.
  name: Lumethic Verifications API
  slug: lumethic-com-verifications-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/lumethic-com/agentic-access/lumethic-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lumethic-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/lumethic-com/plans/lumethic-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumethic-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lumethic-com/rules/lumethic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/lumethic-com-rules.yml
- group: design
  href: https://artifacts.apis.io/lumethic-com/json-ld/lumethic-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lumethic-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/lumethic-com/vocabulary/lumethic-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lumethic-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lumethic-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lumethic-com/data-model/lumethic-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lumethic-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/lumethic-com/errors/lumethic-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lumethic-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lumethic-com/conformance/lumethic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lumethic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lumethic-com/llms/lumethic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lumethic-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/lumethic-com/well-known/lumethic-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lumethic-com-security.txt
- group: auth
  href: https://artifacts.apis.io/lumethic-com/well-known/lumethic-com-lumethic-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lumethic-com-lumethic-security.txt
- group: agent
  href: https://artifacts.apis.io/lumethic-com/well-known/lumethic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumethic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumethic-com/hosts/lumethic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumethic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumethic-com/vendors/lumethic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumethic-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.lumethic.com/en/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lumethic.com/en/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.lumethic.com/en/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lumethic.com/en/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lumethic.com/en/pricing
- group: start
  title: ''
  type: Login
  url: https://www.lumethic.com/en/sign-in
- group: auth
  href: https://artifacts.apis.io/lumethic-com/authentication/lumethic-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lumethic-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lumethic-com/security/lumethic-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lumethic-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lumethic-com/security/lumethic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumethic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumethic.com/
created: '2026-11-17'
description: Lumethic provides a photo verification platform that uses forensic RAW analysis to authenticate images and detect AI‑generated or manipulated content. By comparing a camera’s RAW file against the published image, Lumethic helps photographers, journalists, and content creators prove the authenticity of their shots, ensuring trust and integrity in visual media.
image: https://www.lumethic.com/api/og?title=Verify%20Photo%20Authenticity%20%26%20Image%20Authentication
json_schemas:
- name: APIKeyInfo
  property_count: 10
  slug: lumethic-com-apikey-info
- name: CreateListingRequestApi
  property_count: 11
  slug: lumethic-com-create-listing-request-api
- name: ListingResponse
  property_count: 18
  slug: lumethic-com-listing-response
- name: VerificationApiResponseV2
  property_count: 39
  slug: lumethic-com-verification-api-response-v2
- name: VerificationRequestCreate
  property_count: 6
  slug: lumethic-com-verification-request-create
- name: VerificationRequestResponse
  property_count: 14
  slug: lumethic-com-verification-request-response
jsonld:
- class_count: 70
  name: Lumethic Com Context
  property_count: 197
  slug: lumethic-com-context
layout: provider
modified: '2026-11-17'
name: Lumethic
nav: Providers
network: true
overview: 'Lumethic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including API Keys API, Marketplace API, Public Access API, and 3 more. Tagged areas include Photo Verification, Image Authentication, AI Detection, Forensic Analysis, and Media Integrity.


  The Lumethic catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lumethic''s developer surface includes pricing, authentication, and 23 more developer resources.'
plans:
- name: Lumethic Plans Pricing
  plan_count: 4
  slug: lumethic-com-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Lumethic API Rules
  rule_count: 62
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 9
  slug: lumethic-com-rules
score:
  band: developing
  composite: 53.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 48.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.97
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 80.0
    developer_ergonomics: 13.4
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/lumethic-com/lumethic-com-2026-12-08T225529.png
security:
- kind: authentication
  name: Lumethic Authentication
  slug: lumethic-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Lumethic Domain Security
  slug: lumethic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lumethic Vulnerability Disclosure
  slug: lumethic-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: lumethic-com-create-verification-add-tags-get-image
  slug: lumethic-com-create-verification-add-tags-get-image
  url: https://artifacts.apis.io/lumethic-com/skills/lumethic-com-create-verification-add-tags-get-image.md
- name: lumethic-com-manage-api-keys
  slug: lumethic-com-manage-api-keys
  url: https://artifacts.apis.io/lumethic-com/skills/lumethic-com-manage-api-keys.md
- name: lumethic-com-manage-tags
  slug: lumethic-com-manage-tags
  url: https://artifacts.apis.io/lumethic-com/skills/lumethic-com-manage-tags.md
slug: lumethic-com
tags:
- Photo Verification
- Image Authentication
- AI Detection
- Forensic Analysis
- Media Integrity
website: https://lumethic.com/
---
