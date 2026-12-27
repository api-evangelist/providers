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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Keeper provides password management and privileged access management APIs as documented on the developer portal.
  name: Keeper Security API
  slug: keeper-security-api
- baseURL: https://keepersecurity.com
  baseurl_source: declared
  description: Keeper Security API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-05); not the provider's own document.
  name: Keeper Security API
  slug: keeper-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/keeper/vendors/keeper-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keeper-vendors.yml
- group: design
  href: https://artifacts.apis.io/keeper/rules/keeper-rules.yml
  title: ''
  type: Spectral
  url: rules/keeper-rules.yml
- group: design
  href: https://artifacts.apis.io/keeper/json-ld/keeper-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/keeper-context.jsonld
- group: design
  href: https://artifacts.apis.io/keeper/vocabulary/keeper-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/keeper-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/keeper/data-model/keeper-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keeper-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.keepersecurity.com/security.html
- group: auth
  title: ''
  type: Security
  url: https://keepersecurity.com/security.html
- group: design
  href: https://artifacts.apis.io/keeper/conformance/keeper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keeper-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keeper/llms/keeper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keeper-llms.txt
- group: auth
  href: https://artifacts.apis.io/keeper/well-known/keeper-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keeper-www-security.txt
- group: auth
  href: https://artifacts.apis.io/keeper/well-known/keeper-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/keeper-security.txt
- group: agent
  href: https://artifacts.apis.io/keeper/well-known/keeper-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keeper-well-known.yml
- group: other
  href: https://artifacts.apis.io/keeper/hosts/keeper-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keeper-hosts.yml
- group: build
  href: https://artifacts.apis.io/keeper/packages/keeper-packages.yml
  title: ''
  type: SDKs
  url: packages/keeper-packages.yml
- group: build
  href: https://artifacts.apis.io/keeper/packages/keeper-packages.yml
  title: ''
  type: Packages
  url: packages/keeper-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.keepersecurity.com/legal/terms-of-use/
- group: start
  title: ''
  type: Sandbox
  url: https://www.keepersecurity.com/console/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keepersecurity.com/ar_AE/features/privacy-screen/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Keeper-Security
- group: company
  title: ''
  type: Blog
  url: https://www.keepersecurity.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.keepersecurity.com/getting-started.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.keeper.io/home/
- group: auth
  href: https://artifacts.apis.io/keeper/security/keeper-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/keeper-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/keeper/security/keeper-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/keeper-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/keeper/security/keeper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keeper-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.keepersecurity.com/
coverage:
  checked: '2026-12-05'
  detail: Developer portal provides HTML documentation but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.keepersecurity.com/developer/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Keeper Security provides an identity security platform that delivers password management, privileged access management, secrets management, remote connections, endpoint and database protection for humans, machines and AI agents. The platform is offered to enterprises, businesses, managed service providers and public sector organizations and is built on a zero‑trust, zero‑knowledge architecture with certifications such as FedRAMP High, ISO 27001 and PCI DSS.
image: https://www.keepersecurity.com/assets/images/opengraph/logo-with-tagline.webp
json_schemas:
- name: GetBiApiV1ServicesPartnerCreateLicenseResponse
  property_count: 3
  slug: keeper-get-bi-api-v1-services-partner-create-license-response
jsonld:
- class_count: 1
  name: Keeper Context
  property_count: 3
  slug: keeper-context
layout: provider
modified: '2026-12-04'
name: Keeper Security
nav: Providers
network: true
overview: 'Keeper Security is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Password Management, Privileged Access Management, Secrets Management, Remote Access, and Zero Trust.


  The Keeper Security catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Keeper Security''s developer surface includes sandbox, engineering blog, getting-started guide, and 23 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Keeper Security API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: keeper-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 32.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.57
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 35.6
    contract_quality: 19.9
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    conformance: first-party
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
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keeper/keeper-2026-12-08T222558.png
security:
- kind: domain-security
  name: Keeper Security Domain Security
  slug: keeper-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Keeper Security Vulnerability Disclosure
  slug: keeper-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Keeper Security Trust Center
  slug: keeper-trust-center
  summary_line: GDPR, FIPS 140
slug: keeper
tags:
- Password Management
- Privileged Access Management
- Secrets Management
- Remote Access
- Zero Trust
- Identity Security
- Enterprise Security
- MSP Solutions
website: https://www.keepersecurity.com/
---
