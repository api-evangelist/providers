---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    cli: three_quarters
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Embeddables Agentic Access
  operation_count: 11
  slug: embeddables-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 12
apis:
- baseURL: https://api.embeddables.com
  baseurl_source: declared
  description: The Embeddables API from Embeddables, for embeddables.
  name: Embeddables Embeddables API
  slug: embeddables-embeddables-api
- baseURL: https://api.embeddables.com
  baseurl_source: declared
  description: The Entries API from Embeddables, for entries.
  name: Embeddables Entries API
  slug: embeddables-entries-api
- baseURL: https://api.embeddables.com
  baseurl_source: declared
  description: The EntriesPageViews API from Embeddables, for entriespageviews.
  name: Embeddables Entries Page Views API
  slug: embeddables-entriespageviews-api
- baseURL: https://api.embeddables.com
  baseurl_source: declared
  description: The Events API from Embeddables, for events.
  name: Embeddables Events API
  slug: embeddables-events-api
- baseURL: https://api.embeddables.com
  baseurl_source: declared
  description: The Experiments API from Embeddables, for experiments.
  name: Embeddables Experiments API
  slug: embeddables-experiments-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/embeddables/agentic-access/embeddables-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/embeddables-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/embeddables/plans/embeddables-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/embeddables-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/embeddables/rules/embeddables-rules.yml
  title: ''
  type: Spectral
  url: rules/embeddables-rules.yml
- group: design
  href: https://artifacts.apis.io/embeddables/json-ld/embeddables-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/embeddables-context.jsonld
- group: design
  href: https://artifacts.apis.io/embeddables/vocabulary/embeddables-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/embeddables-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/embeddables/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/embeddables/data-model/embeddables-data-model.yml
  title: ''
  type: DataModel
  url: data-model/embeddables-data-model.yml
- group: design
  href: https://artifacts.apis.io/embeddables/components/embeddables-components.yml
  title: ''
  type: Components
  url: components/embeddables-components.yml
- group: build
  href: https://artifacts.apis.io/embeddables/cli/embeddables-cli.yml
  title: ''
  type: CLI
  url: cli/embeddables-cli.yml
- group: operate
  href: https://artifacts.apis.io/embeddables/changelog/embeddables-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/embeddables-changelog.yml
- group: design
  href: https://artifacts.apis.io/embeddables/conventions/embeddables-conventions.yml
  title: ''
  type: Conventions
  url: conventions/embeddables-conventions.yml
- group: auth
  href: https://artifacts.apis.io/embeddables/authentication/embeddables-authentication.yml
  title: ''
  type: Authentication
  url: authentication/embeddables-authentication.yml
- group: operate
  href: https://artifacts.apis.io/embeddables/lifecycle/embeddables-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/embeddables-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/embeddables/lifecycle/embeddables-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/embeddables-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/embeddables/errors/embeddables-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/embeddables-problem-types.yml
- group: design
  href: https://artifacts.apis.io/embeddables/conformance/embeddables-conformance.yml
  title: ''
  type: Conformance
  url: conformance/embeddables-conformance.yml
- group: other
  href: https://artifacts.apis.io/embeddables/overlays/embeddables-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/embeddables-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/embeddables/llms/embeddables-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/embeddables-llms.txt
- group: other
  href: https://artifacts.apis.io/embeddables/a2a/embeddables-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/embeddables-a2a.yml
- group: agent
  href: https://artifacts.apis.io/embeddables/well-known/embeddables-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/embeddables-well-known.yml
- group: other
  href: https://artifacts.apis.io/embeddables/hosts/embeddables-hosts.yml
  title: ''
  type: Hosts
  url: hosts/embeddables-hosts.yml
- group: build
  href: https://artifacts.apis.io/embeddables/integrations/embeddables-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/embeddables-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/embeddables/vendors/embeddables-vendors.yml
  title: ''
  type: Vendors
  url: vendors/embeddables-vendors.yml
- group: build
  href: https://artifacts.apis.io/embeddables/packages/embeddables-packages.yml
  title: ''
  type: SDKs
  url: packages/embeddables-packages.yml
- group: build
  href: https://artifacts.apis.io/embeddables/packages/embeddables-packages.yml
  title: ''
  type: Packages
  url: packages/embeddables-packages.yml
- group: auth
  href: https://artifacts.apis.io/embeddables/security/embeddables-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/embeddables-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://embeddables.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.embeddables.com/welcome
- group: docs
  title: ''
  type: APIReference
  url: https://docs.embeddables.com/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.embeddables.com/builder/overview
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.embeddables.com/reference/changelog/changelog
- group: start
  title: ''
  type: Login
  url: https://app.embeddables.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://embeddables.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://embeddables.com/terms-and-conditions
created: '2026-12-15'
description: Embeddables (Savvy Technology Inc. DBA Embeddables) is a platform for building embeddable customer experiences such as quizzes, intake forms and onboarding flows, with a visual Builder, a local CLI for code and AI-assisted authoring, a Web App for projects, split-testing experiments, entries and analytics, and a newer Embeddables API (read access to embeddables, versions, experiments and entries plus event creation) available on request. As of December 2026 its homepage says it is pausing new brands while it upgrades the platform.
image: https://embeddables.com/assets/og/default.png
json_schemas:
- name: EmbeddableVersion
  property_count: 3
  slug: embeddables-embeddable-version
- name: EntryEventRequest
  property_count: 5
  slug: embeddables-entry-event-request
- name: EntryPageViews
  property_count: 8
  slug: embeddables-entry-page-views
- name: Entry
  property_count: 8
  slug: embeddables-entry
- name: Event
  property_count: 18
  slug: embeddables-event
- name: Experiment
  property_count: 17
  slug: embeddables-experiment
jsonld:
- class_count: 18
  name: Embeddables Context
  property_count: 53
  slug: embeddables-context
layout: provider
modified: '2026-12-15'
name: Embeddables
nav: Providers
network: true
overview: 'Embeddables publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Embeddables API, Entries API, Entries Page Views API, and 2 more. Tagged areas include Company, Forms, Quizzes, Customer Onboarding, and No-Code.


  The Embeddables catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Embeddables'' developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, and 28 more developer resources.'
plans:
- name: Embeddables Plans Pricing
  plan_count: 1
  slug: embeddables-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Embeddables Rate Limits
  slug: embeddables-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Embeddables API Rules
  rule_count: 40
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 3
  slug: embeddables-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.16
  coverage:
    artifact_dirs: 30
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -4.3
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 66.8
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Embeddables Authentication
  slug: embeddables-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Embeddables Domain Security
  slug: embeddables-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: embeddables-export-entries
  slug: embeddables-export-entries
  url: https://artifacts.apis.io/embeddables/skills/embeddables-export-entries.md
- name: embeddables-inspect-embeddable
  slug: embeddables-inspect-embeddable
  url: https://artifacts.apis.io/embeddables/skills/embeddables-inspect-embeddable.md
- name: embeddables-review-experiments
  slug: embeddables-review-experiments
  url: https://artifacts.apis.io/embeddables/skills/embeddables-review-experiments.md
- name: embeddables-track-custom-event
  slug: embeddables-track-custom-event
  url: https://artifacts.apis.io/embeddables/skills/embeddables-track-custom-event.md
slug: embeddables
tags:
- Company
- Forms
- Quizzes
- Customer Onboarding
- No-Code
- Split Testing
- Analytics
website: https://embeddables.com
---
