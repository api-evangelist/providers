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
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: meibo Agentic Access
  operation_count: 9
  slug: meibo-io-agentic-access
  summary_line: 9 operations · 5 acting
api_count: 1
apis:
- description: Reads and changes an owner's meibo school and club directories.
  name: meibo API
  slug: meibo-api
- baseURL: https://api.meibo.io
  baseurl_source: declared
  description: The families and staff listed in the directory.
  name: meibo Entries API
  slug: meibo-io-entries-api
- baseURL: https://api.meibo.io
  baseurl_source: declared
  description: Inviting families by email.
  name: meibo Invites API
  slug: meibo-io-invites-api
- baseURL: https://api.meibo.io
  baseurl_source: declared
  description: Entries waiting for approval, entries someone reported, and entries published after pre-screening in the last 7 days.
  name: meibo Moderation API
  slug: meibo-io-moderation-api
- baseURL: https://api.meibo.io
  baseurl_source: declared
  description: The directory's name, preset, groups and logo.
  name: meibo Settings API
  slug: meibo-io-settings-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/meibo-io/agentic-access/meibo-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/meibo-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/meibo-io/rules/meibo-io-rules.yml
  title: ''
  type: Spectral
  url: rules/meibo-io-rules.yml
- group: design
  href: https://artifacts.apis.io/meibo-io/json-ld/meibo-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/meibo-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/meibo-io/vocabulary/meibo-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meibo-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/meibo-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/meibo-io/data-model/meibo-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meibo-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/meibo-io/errors/meibo-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meibo-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meibo-io/conformance/meibo-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meibo-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meibo-io/llms/meibo-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meibo-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/meibo-io/well-known/meibo-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meibo-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/meibo-io/hosts/meibo-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meibo-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/meibo-io/vendors/meibo-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meibo-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://meibo.io/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://meibo.io/get-started/
- group: auth
  href: https://artifacts.apis.io/meibo-io/authentication/meibo-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meibo-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/meibo-io/security/meibo-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meibo-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meibo.io/
- group: docs
  title: ''
  type: Documentation
  url: https://meibo.io/developers/
- group: docs
  title: ''
  type: APIReference
  url: https://meibo.io/developers/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meibo.io/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meibo.io/privacy-policy/
created: '2026-11-18'
description: Meibo provides private directory services for schools and clubs, allowing families and staff to create, manage, and share directory entries securely. Users can sign up, approve entries, and control access via links, QR codes, or email invitations. The platform offers tiered pricing based on entry counts, AI assistant integration for roster imports, and robust moderation tools. Meibo emphasizes privacy, with data protected and only accessible to approved members.
image: https://public.fennec.studio/storefronts/media/og-meibo-1200x630.png
jsonld:
- class_count: 33
  name: Meibo Io Context
  property_count: 56
  slug: meibo-io-context
layout: provider
modified: '2026-11-18'
name: meibo
nav: Providers
network: true
overview: 'meibo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Entries API, Invites API, Moderation API, and 2 more. Tagged areas include Education, Directory, Privacy, Software-as-a-Service, and Schools.


  The meibo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  meibo''s developer surface includes getting-started guide, authentication, documentation, API reference, and 17 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: meibo API Rules
  rule_count: 61
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 1
  slug: meibo-io-rules
score:
  band: developing
  composite: 41.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 18.4
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.8
  coverage:
    artifact_dirs: 21
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 45.8
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/meibo-io/meibo-io-2026-12-08T230646.png
security:
- kind: authentication
  name: meibo Authentication
  slug: meibo-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: meibo Domain Security
  slug: meibo-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: directory
  slug: meibo-io-directory
  url: https://artifacts.apis.io/meibo-io/skills/meibo-io-directory.md
slug: meibo-io
tags:
- Education
- Directory
- Privacy
- Software-as-a-Service
- Schools
website: https://meibo.io/
---
