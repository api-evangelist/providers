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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
  score: 20.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Shared real-time drive API for teams and AI agents.
  name: FlashDrive API
  slug: flashdrive-api-2
- description: FlashDrive API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: FlashDrive API
  slug: flashdrive-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/flashdrive/plans/flashdrive-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flashdrive-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/flashdrive/rules/flashdrive-rules.yml
  title: ''
  type: Spectral
  url: rules/flashdrive-rules.yml
- group: design
  href: https://artifacts.apis.io/flashdrive/json-ld/flashdrive-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flashdrive-context.jsonld
- group: design
  href: https://artifacts.apis.io/flashdrive/vocabulary/flashdrive-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flashdrive-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flashdrive/data-model/flashdrive-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flashdrive-data-model.yml
- group: build
  href: https://artifacts.apis.io/flashdrive/cli/flashdrive-cli.yml
  title: ''
  type: CLI
  url: cli/flashdrive-cli.yml
- group: operate
  href: https://artifacts.apis.io/flashdrive/changelog/flashdrive-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/flashdrive-changelog.yml
- group: design
  href: https://artifacts.apis.io/flashdrive/conventions/flashdrive-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/flashdrive-conventions.yml
- group: design
  href: https://artifacts.apis.io/flashdrive/conventions/flashdrive-conventions.yml
  title: ''
  type: Conventions
  url: conventions/flashdrive-conventions.yml
- group: auth
  href: https://artifacts.apis.io/flashdrive/authentication/flashdrive-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flashdrive-authentication.yml
- group: design
  href: https://artifacts.apis.io/flashdrive/conformance/flashdrive-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flashdrive-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flashdrive/llms/flashdrive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flashdrive-llms.txt
- group: other
  href: https://artifacts.apis.io/flashdrive/hosts/flashdrive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flashdrive-hosts.yml
- group: other
  href: https://artifacts.apis.io/flashdrive/vendors/flashdrive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flashdrive-vendors.yml
- group: build
  href: https://artifacts.apis.io/flashdrive/packages/flashdrive-packages.yml
  title: ''
  type: SDKs
  url: packages/flashdrive-packages.yml
- group: build
  href: https://artifacts.apis.io/flashdrive/packages/flashdrive-packages.yml
  title: ''
  type: Packages
  url: packages/flashdrive-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://flashdrive.com/team/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.flashdrive.space
- group: auth
  href: https://artifacts.apis.io/flashdrive/security/flashdrive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flashdrive-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flashdrive/security/flashdrive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flashdrive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flashdrive.com
- group: docs
  title: ''
  type: Documentation
  url: https://app.flashdrive.space/
- group: docs
  title: ''
  type: APIReference
  url: https://app.flashdrive.space/
- group: company
  title: ''
  type: Blog
  url: https://flashdrive.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://flashdrive.com/pricing/
- group: operate
  title: ''
  type: Roadmap
  url: https://flashdrive.com/roadmap/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flashdrive.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flashdrive.com/privacy/
- group: auth
  title: ''
  type: Security
  url: https://flashdrive.com/security/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.evokoa.com
coverage:
  checked: '2026-12-16'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://app.flashdrive.space/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: FlashDrive provides a shared real-time drive built for AI agents and collaborative teams. It enables simultaneous access to files, sandboxed token‑based permissions, and integrates with AI workflows. Plans include storage, activity tracking, and secure sandbox tokens lasting from minutes to hours. The service emphasizes continuous availability, large‑file handling without local storage, and a focus on AI‑centric use cases.
image: https://flashdrive.com/og-image-v4.png
json_schemas:
- name: GetV1MeResponse
  property_count: 6
  slug: flashdrive-get-v1-me-response
- name: GetV1OrganizationsOrganizationidInvitationsResponse
  property_count: 11
  slug: flashdrive-get-v1-organizations-organizationid-invitations-response
- name: GetV1OrganizationsOrganizationidResponse
  property_count: 10
  slug: flashdrive-get-v1-organizations-organizationid-response
- name: GetV1WorkspacesWorkspaceidApiKeysResponse
  property_count: 10
  slug: flashdrive-get-v1-workspaces-workspaceid-api-keys-response
- name: GetV1WorkspacesWorkspaceidInheritedMembersResponse
  property_count: 7
  slug: flashdrive-get-v1-workspaces-workspaceid-inherited-members-response
- name: PostV1WorkspacesWorkspaceidApiKeysResponse
  property_count: 12
  slug: flashdrive-post-v1-workspaces-workspaceid-api-keys-response
jsonld:
- class_count: 38
  name: Flashdrive Context
  property_count: 38
  slug: flashdrive-context
layout: provider
modified: '2026-12-16'
name: FlashDrive
nav: Providers
network: true
overview: 'FlashDrive is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Artificial Intelligence, Collaboration, and Real-Time.


  The FlashDrive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FlashDrive''s developer surface includes CLI, changelog, authentication, documentation, API reference, engineering blog, pricing, and 23 more developer resources.'
plans:
- name: FlashDrive Plans Pricing
  plan_count: 2
  slug: flashdrive-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: FlashDrive API Rules
  rule_count: 44
  severity_counts:
    error: 38
    hint: 0
    info: 4
    warn: 2
  slug: flashdrive-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.78
      facet: regulatory
      mean: 15.1
      score: 33.6
      weight: 0.15
    base: 41.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.91
  coverage:
    artifact_dirs: 22
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 55.8
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 43.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FlashDrive Authentication
  slug: flashdrive-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FlashDrive Domain Security
  slug: flashdrive-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: FlashDrive Vulnerability Disclosure
  slug: flashdrive-vulnerability-disclosure
  summary_line: no policy recorded
slug: flashdrive
tags:
- Company
- Storage
- Artificial Intelligence
- Collaboration
- Real-Time
website: https://flashdrive.com
---
