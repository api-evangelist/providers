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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for decentralized identity operations as documented in Partisia's developer docs.
  name: Decentralized Identity API
  slug: decentralized-identity-api
- baseURL: https://wallet.partisia.com
  baseurl_source: declared
  description: Partisia API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Partisia API
  slug: partisia-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/partisia/rules/partisia-rules.yml
  title: ''
  type: Spectral
  url: rules/partisia-rules.yml
- group: design
  href: https://artifacts.apis.io/partisia/json-ld/partisia-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/partisia-context.jsonld
- group: design
  href: https://artifacts.apis.io/partisia/vocabulary/partisia-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/partisia-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/partisia/data-model/partisia-data-model.yml
  title: ''
  type: DataModel
  url: data-model/partisia-data-model.yml
- group: auth
  href: https://artifacts.apis.io/partisia/authentication/partisia-authentication.yml
  title: ''
  type: Authentication
  url: authentication/partisia-authentication.yml
- group: design
  href: https://artifacts.apis.io/partisia/conformance/partisia-conformance.yml
  title: ''
  type: Conformance
  url: conformance/partisia-conformance.yml
- group: agent
  href: https://artifacts.apis.io/partisia/llms/partisia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/partisia-llms.txt
- group: auth
  href: https://artifacts.apis.io/partisia/well-known/partisia-wallet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/partisia-wallet-security.txt
- group: auth
  href: https://artifacts.apis.io/partisia/well-known/partisia-staging-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/partisia-staging-security.txt
- group: auth
  href: https://artifacts.apis.io/partisia/well-known/partisia-staging-docs-partisia-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/partisia-staging-docs-partisia-com-security.txt
- group: auth
  href: https://artifacts.apis.io/partisia/well-known/partisia-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/partisia-security.txt
- group: agent
  href: https://artifacts.apis.io/partisia/well-known/partisia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/partisia-well-known.yml
- group: other
  href: https://artifacts.apis.io/partisia/hosts/partisia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/partisia-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://www.partisia.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.partisia.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.partisia.com/press/
- group: company
  title: ''
  type: Blog
  url: https://www.partisia.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.partisia.com/decentralized-identity/reference/terminology.html
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.partisia.com/decentralized-identity/quickstart.html
- group: docs
  title: ''
  type: Documentation
  url: https://docs.partisia.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/partisia
- group: auth
  href: https://artifacts.apis.io/partisia/security/partisia-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/partisia-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/partisia/security/partisia-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/partisia-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/partisia/security/partisia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/partisia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.partisia.com
coverage:
  checked: '2026-12-18'
  detail: Developer docs are served as a JavaScript-rendered SPA, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.partisia.com/decentralized-identity/reference/terminology.html
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Partisia builds decentralized identity infrastructure, enabling organizations to verify age, identity, or access rights without storing personal data. Founded in Aarhus, Denmark in 2008, the company leverages decades of cryptographic research from Aarhus University to provide confidential computing solutions and digital credential APIs. It collaborates on EU digital identity standards and serves sectors like finance, government, and healthcare.
image: https://www.partisia.com/og-default.png
json_schemas:
- name: GetPresentationOid4VpAuthorizationRequest14Eb99D399Dda3264A0
  property_count: 1
  slug: partisia-get-presentation-oid4-vp-authorization-request14-eb99-d399-dda3264-a0
- name: PatchAdminTenantsCodeRequest
  property_count: 8
  slug: partisia-patch-admin-tenants-code-request
- name: PostAdminTenantsRequest
  property_count: 9
  slug: partisia-post-admin-tenants-request
- name: PostCredentialConfigurationCreateRequest
  property_count: 6
  slug: partisia-post-credential-configuration-create-request
- name: PostIssuanceOid4VciStatusRequest
  property_count: 2
  slug: partisia-post-issuance-oid4-vci-status-request
- name: PostRequest
  property_count: 3
  slug: partisia-post-request
jsonld:
- class_count: 29
  name: Partisia Context
  property_count: 42
  slug: partisia-context
layout: provider
modified: '2026-12-18'
name: Partisia
nav: Providers
network: true
overview: 'Partisia is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Decentralized Identity, Digital Credentials, Workforce Access, Age Verification, and Credential APIs.


  The Partisia catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Partisia''s developer surface includes authentication, engineering blog, API reference, getting-started guide, documentation, and 20 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Partisia API Rules
  rule_count: 45
  severity_counts:
    error: 38
    hint: 0
    info: 3
    warn: 4
  slug: partisia-rules
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 31.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.58
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 41.9
    discoverability: 76.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Partisia Authentication
  slug: partisia-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Partisia Domain Security
  slug: partisia-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Partisia Vulnerability Disclosure
  slug: partisia-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Partisia Trust Center
  slug: partisia-trust-center
  summary_line: trust center published
slug: partisia
tags:
- Decentralized Identity
- Digital Credentials
- Workforce Access
- Age Verification
- Credential APIs
website: https://www.partisia.com
---
