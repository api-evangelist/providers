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
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 52.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 30
  human_in_the_loop: 0
  name: Proxy Mail QA Agentic Access
  operation_count: 61
  slug: proxymail-qa-agentic-access
  summary_line: 61 operations · 30 acting
api_count: 1
apis:
- baseURL: https://api.proxymail.qa
  baseurl_source: declared
  description: The Addresses API from Proxy Mail QA — 21 operation(s) for addresses.
  name: Proxy Mail QA Addresses API
  slug: proxymail-qa-addresses-api
- baseURL: https://api.proxymail.qa
  baseurl_source: declared
  description: The Cleanup List API from Proxy Mail QA — 1 operation(s) for cleanup list.
  name: Proxy Mail QA Cleanup List API
  slug: proxymail-qa-cleanup-list-api
- baseURL: https://api.proxymail.qa
  baseurl_source: declared
  description: The Flow Checks API from Proxy Mail QA — 1 operation(s) for flow checks.
  name: Proxy Mail QA Flow Checks API
  slug: proxymail-qa-flow-checks-api
- baseURL: https://api.proxymail.qa
  baseurl_source: declared
  description: The Form Sections API from Proxy Mail QA — 2 operation(s) for form sections.
  name: Proxy Mail QA Form Sections API
  slug: proxymail-qa-form-sections-api
- baseURL: https://api.proxymail.qa
  baseurl_source: declared
  description: The Form Values API from Proxy Mail QA — 1 operation(s) for form values.
  name: Proxy Mail QA Form Values API
  slug: proxymail-qa-form-values-api
- baseURL: https://api.proxymail.qa
  baseurl_source: declared
  description: The Project API from Proxy Mail QA — 12 operation(s) for project.
  name: Proxy Mail QA Project API
  slug: proxymail-qa-project-api
- baseURL: https://api.proxymail.qa
  baseurl_source: declared
  description: The Runs API from Proxy Mail QA — 5 operation(s) for runs.
  name: Proxy Mail QA Runs API
  slug: proxymail-qa-runs-api
- baseURL: https://api.proxymail.qa
  baseurl_source: declared
  description: The Signup Starters API from Proxy Mail QA — 1 operation(s) for signup starters.
  name: Proxy Mail QA Signup Starters API
  slug: proxymail-qa-signup-starters-api
- baseURL: https://api.proxymail.qa
  baseurl_source: declared
  description: The Variants API from Proxy Mail QA — 2 operation(s) for variants.
  name: Proxy Mail QA Variants API
  slug: proxymail-qa-variants-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/proxymail-qa/capabilities/proxymail-qa-capability-edges.yml
  title: Proxy Mail QA Business Capability Map
  type: CapabilityMap
  url: capabilities/proxymail-qa-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/proxymail-qa/agentic-access/proxymail-qa-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proxymail-qa-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/proxymail-qa/rules/proxymail-qa-rules.yml
  title: ''
  type: Spectral
  url: rules/proxymail-qa-rules.yml
- group: design
  href: https://artifacts.apis.io/proxymail-qa/json-ld/proxymail-qa-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proxymail-qa-context.jsonld
- group: design
  href: https://artifacts.apis.io/proxymail-qa/vocabulary/proxymail-qa-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proxymail-qa-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/proxymail-qa/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/proxymail-qa/data-model/proxymail-qa-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proxymail-qa-data-model.yml
- group: build
  href: https://artifacts.apis.io/proxymail-qa/cli/proxymail-qa-cli.yml
  title: ''
  type: CLI
  url: cli/proxymail-qa-cli.yml
- group: operate
  href: https://artifacts.apis.io/proxymail-qa/changelog/proxymail-qa-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/proxymail-qa-changelog.yml
- group: auth
  href: https://artifacts.apis.io/proxymail-qa/authentication/proxymail-qa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proxymail-qa-authentication.yml
- group: design
  href: https://artifacts.apis.io/proxymail-qa/errors/proxymail-qa-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/proxymail-qa-problem-types.yml
- group: design
  href: https://artifacts.apis.io/proxymail-qa/conformance/proxymail-qa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proxymail-qa-conformance.yml
- group: agent
  href: https://artifacts.apis.io/proxymail-qa/llms/proxymail-qa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proxymail-qa-llms.txt
- group: auth
  href: https://artifacts.apis.io/proxymail-qa/well-known/proxymail-qa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proxymail-qa-security.txt
- group: auth
  href: https://artifacts.apis.io/proxymail-qa/well-known/proxymail-qa-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proxymail-qa-app-security.txt
- group: auth
  href: https://artifacts.apis.io/proxymail-qa/well-known/proxymail-qa-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proxymail-qa-api-security.txt
- group: agent
  href: https://artifacts.apis.io/proxymail-qa/well-known/proxymail-qa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proxymail-qa-well-known.yml
- group: other
  href: https://artifacts.apis.io/proxymail-qa/hosts/proxymail-qa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proxymail-qa-hosts.yml
- group: other
  href: https://artifacts.apis.io/proxymail-qa/vendors/proxymail-qa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proxymail-qa-vendors.yml
- group: build
  href: https://artifacts.apis.io/proxymail-qa/packages/proxymail-qa-packages.yml
  title: ''
  type: SDKs
  url: packages/proxymail-qa-packages.yml
- group: build
  href: https://artifacts.apis.io/proxymail-qa/packages/proxymail-qa-packages.yml
  title: ''
  type: Packages
  url: packages/proxymail-qa-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://proxymail.qa/support
- group: operate
  title: ''
  type: StatusPage
  url: https://proxymailqa.statuspage.io
- group: auth
  title: ''
  type: Security
  url: https://proxymail.qa/security
- group: docs
  title: ''
  type: Documentation
  url: https://proxymail.qa/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://proxymail.qa/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://proxymail.qa/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://proxymail.qa/llms.txt
- group: auth
  href: https://artifacts.apis.io/proxymail-qa/security/proxymail-qa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proxymail-qa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proxymail-qa/security/proxymail-qa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxymail-qa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proxymail.qa/
- group: commercial
  title: ''
  type: Pricing
  url: https://proxymail.qa/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proxymail.qa/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proxymail.qa/privacy
created: '2026-11-22'
description: Proxy Mail QA provides private, disposable inboxes for developers to test login flows, password resets, magic links, and other email-based authentication mechanisms. It offers a web app and API that generate random email addresses on domains like mailclub.dev, enable.li, and valida.te.it. Users can create free accounts without credit cards, view inbox dashboards, and integrate with CI pipelines via npm and Python SDKs. The service supports multiple AI agents and app builders, and includes a Chrome extension for auto-filling sign‑up forms. It is designed for testing, not for personal email use.
image: https://proxymail.qa/og.png
json_schemas:
- name: CustomFieldInput
  property_count: 9
  slug: proxymail-qa-custom-field-input
- name: EmailChecks
  property_count: 6
  slug: proxymail-qa-email-checks
- name: FormValues
  property_count: 6
  slug: proxymail-qa-form-values
- name: Run
  property_count: 12
  slug: proxymail-qa-run
- name: SignupFormChange
  property_count: 11
  slug: proxymail-qa-signup-form-change
- name: SignupFormSpec
  property_count: 6
  slug: proxymail-qa-signup-form-spec
jsonld:
- class_count: 34
  name: Proxymail Qa Context
  property_count: 143
  slug: proxymail-qa-context
layout: provider
modified: '2026-11-22'
name: Proxy Mail QA
nav: Providers
network: true
overview: 'Proxy Mail QA publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Addresses API, Cleanup List API, Flow Checks API, and 6 more. Tagged areas include Email, Testing, QA, and Disposable.


  The Proxy Mail QA catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Proxy Mail QA''s developer surface includes CLI, changelog, authentication, support, documentation, getting-started guide, API reference, and 27 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Proxy Mail QA API Rules
  rule_count: 59
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 7
  slug: proxymail-qa-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 51.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.1
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 76.3
    developer_ergonomics: 62.2
    discoverability: 75.0
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
security:
- kind: authentication
  name: Proxy Mail QA Authentication
  slug: proxymail-qa-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Proxy Mail QA Domain Security
  slug: proxymail-qa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Proxy Mail QA Vulnerability Disclosure
  slug: proxymail-qa-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: proxymail-qa-create-address-and-wait-for-code
  slug: proxymail-qa-create-address-and-wait-for-code
  url: https://artifacts.apis.io/proxymail-qa/skills/proxymail-qa-create-address-and-wait-for-code.md
slug: proxymail-qa
tags:
- Email
- Testing
- QA
- Disposable
website: https://proxymail.qa/
---
