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
  band: agent-native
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 5
  name: Verified Handles Agentic Access
  operation_count: 109
  slug: verifiedhandles-org-agentic-access
  summary_line: 109 operations · 55 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: This document.
  name: Verified Handles About the API
  slug: verifiedhandles-org-about-the-api-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: Applying for a new entry, with what shows it should have one.
  name: Verified Handles Applying for an entry API
  slug: verifiedhandles-org-applying-for-an-entry-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: Proving that you run the person or organisation an entry is about.
  name: Verified Handles Claiming an entry API
  slug: verifiedhandles-org-claiming-an-entry-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: 'The OAuth endpoints an MCP client uses to connect to a person’s account: where to send them to sign in (the discovery documents), its tokens, refreshing them, and disconnecting.'
  name: Verified Handles Connecting an app API
  slug: verifiedhandles-org-connecting-an-app-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: The Contributing API from Verified Handles, for contributing.
  name: Verified Handles Contributing API
  slug: verifiedhandles-org-contributing-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: Making an entry live, from a Wikidata item or by hand, with no review step.
  name: Verified Handles Creating entries API
  slug: verifiedhandles-org-creating-entries-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: An edit to an entry you have started and not saved, kept with your account for 30 days after its last change.
  name: Verified Handles Drafts API
  slug: verifiedhandles-org-drafts-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: 'An entry: who or what it is, its handles and its images.'
  name: Verified Handles Entries API
  slug: verifiedhandles-org-entries-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: One entry’s settings, its Wikidata item, merges, restores and bulk changes.
  name: Verified Handles Entry manager API
  slug: verifiedhandles-org-entry-manager-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: 'Every revision of an entry: the history kept from the old wiki and each edit made since.'
  name: Verified Handles History API
  slug: verifiedhandles-org-history-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: 'Asking for a change to an entry, or for a new entry, with an account: a reviewer looks at it before it goes live. Anyone with an account may propose.'
  name: Verified Handles Proposing changes API
  slug: verifiedhandles-org-proposing-changes-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: Telling the site that something on an entry is wrong, out of date or abusive.
  name: Verified Handles Reporting an entry API
  slug: verifiedhandles-org-reporting-an-entry-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: Finding entries by name, words, a Wikidata QID or a VHID.
  name: Verified Handles Search API
  slug: verifiedhandles-org-search-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: 'What the Verified Handles app sends the site besides its reads: its crash reports.'
  name: Verified Handles The app API
  slug: verifiedhandles-org-the-app-api
- baseURL: https://verifiedhandles.org
  baseurl_source: declared
  description: Who you are and what you may do, your preferences, the terms you accepted, where you are signed in, and deleting your account.
  name: Verified Handles Your account API
  slug: verifiedhandles-org-your-account-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/verifiedhandles-org/capabilities/verifiedhandles-org-capability-edges.yml
  title: Verified Handles Business Capability Map
  type: CapabilityMap
  url: capabilities/verifiedhandles-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/verifiedhandles-org/agentic-access/verifiedhandles-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verifiedhandles-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/verifiedhandles-org/rules/verifiedhandles-org-rules.yml
  title: ''
  type: Spectral
  url: rules/verifiedhandles-org-rules.yml
- group: design
  href: https://artifacts.apis.io/verifiedhandles-org/json-ld/verifiedhandles-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/verifiedhandles-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/verifiedhandles-org/vocabulary/verifiedhandles-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/verifiedhandles-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/verifiedhandles-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/verifiedhandles-org/data-model/verifiedhandles-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/verifiedhandles-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/verifiedhandles-org/conventions/verifiedhandles-org-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/verifiedhandles-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/verifiedhandles-org/conventions/verifiedhandles-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/verifiedhandles-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/verifiedhandles-org/errors/verifiedhandles-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verifiedhandles-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verifiedhandles-org/conformance/verifiedhandles-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verifiedhandles-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verifiedhandles-org/llms/verifiedhandles-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verifiedhandles-org-llms.txt
- group: auth
  href: https://artifacts.apis.io/verifiedhandles-org/well-known/verifiedhandles-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/verifiedhandles-org-security.txt
- group: agent
  href: https://artifacts.apis.io/verifiedhandles-org/well-known/verifiedhandles-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verifiedhandles-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/verifiedhandles-org/hosts/verifiedhandles-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verifiedhandles-org-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://verifiedhandles.org/policies/tos
- group: auth
  title: ''
  type: Security
  url: https://verifiedhandles.org/policies/security
- group: start
  title: ''
  type: Sandbox
  url: https://verifiedhandles.org/console
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://verifiedhandles.org/policies/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://verifiedhandles.org/news
- group: start
  title: ''
  type: Login
  url: https://verifiedhandles.org/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://verifiedhandles.org/guides
- group: docs
  title: ''
  type: APIReference
  url: https://verifiedhandles.org/developers
- group: auth
  href: https://artifacts.apis.io/verifiedhandles-org/authentication/verifiedhandles-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verifiedhandles-org-authentication.yml
- group: auth
  href: https://artifacts.apis.io/verifiedhandles-org/security/verifiedhandles-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verifiedhandles-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verifiedhandles-org/security/verifiedhandles-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verifiedhandles-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verifiedhandles.org/
created: '2026-11-27'
description: Verified Handles is a non‑profit directory that aggregates official social‑media accounts for people, organisations and brands. It provides searchable listings, VHIDs (unique identifiers), and open data downloads, helping users verify authenticity across platforms such as X, Facebook, Instagram, TikTok and more. The service is run by JEMEDIA and offers public APIs for developers to query handle data, access rate‑limit information, and integrate verification into applications.
image: https://verifiedhandles.org/static/og-default.f82188b1a9.png
json_schemas:
- name: AccountData
  property_count: 26
  slug: verifiedhandles-org-account-data
- name: AppEditChanges
  property_count: 24
  slug: verifiedhandles-org-app-edit-changes
- name: EditContext
  property_count: 20
  slug: verifiedhandles-org-edit-context
- name: EditPayload
  property_count: 22
  slug: verifiedhandles-org-edit-payload
- name: EditorContext
  property_count: 27
  slug: verifiedhandles-org-editor-context
- name: Entity
  property_count: 24
  slug: verifiedhandles-org-entity
jsonld:
- class_count: 90
  name: Verifiedhandles Org Context
  property_count: 355
  slug: verifiedhandles-org-context
layout: provider
modified: '2026-11-27'
name: Verified Handles
nav: Providers
network: true
overview: 'Verified Handles publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including About the API, Applying for an entry API, Claiming an entry API, and 12 more. Tagged areas include Directory, Social Media, Verification, Open Data, and Non-Profit.


  The Verified Handles catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Verified Handles'' developer surface includes sandbox, documentation, API reference, authentication, and 23 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Verified Handles API Rules
  rule_count: 68
  severity_counts:
    error: 47
    hint: 0
    info: 4
    warn: 17
  slug: verifiedhandles-org-rules
score:
  band: developing
  composite: 45.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 13.3
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.77
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 36.6
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Verified Handles Authentication
  slug: verifiedhandles-org-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Verified Handles Domain Security
  slug: verifiedhandles-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Verified Handles Vulnerability Disclosure
  slug: verifiedhandles-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: verifiedhandles-org-apply-for-entry
  slug: verifiedhandles-org-apply-for-entry
  url: https://artifacts.apis.io/verifiedhandles-org/skills/verifiedhandles-org-apply-for-entry.md
- name: verifiedhandles-org-claim-entry
  slug: verifiedhandles-org-claim-entry
  url: https://artifacts.apis.io/verifiedhandles-org/skills/verifiedhandles-org-claim-entry.md
- name: verifiedhandles-org-manage-saved-entries
  slug: verifiedhandles-org-manage-saved-entries
  url: https://artifacts.apis.io/verifiedhandles-org/skills/verifiedhandles-org-manage-saved-entries.md
- name: verifiedhandles-org-propose-change
  slug: verifiedhandles-org-propose-change
  url: https://artifacts.apis.io/verifiedhandles-org/skills/verifiedhandles-org-propose-change.md
slug: verifiedhandles-org
tags:
- Directory
- Social Media
- Verification
- Open Data
- Non-Profit
website: https://verifiedhandles.org/
---
