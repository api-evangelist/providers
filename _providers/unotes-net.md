---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: uNotes Agentic Access
  operation_count: 1
  slug: unotes-net-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- baseURL: https://unotes.net
  baseurl_source: declared
  description: No-key calculators, each with a page at /tools.
  name: uNotes Free tools API
  slug: unotes-net-free-tools-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/unotes-net/data-model/unotes-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unotes-net-data-model.yml
- group: agent
  href: https://artifacts.apis.io/unotes-net/agentic-access/unotes-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unotes-net-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/unotes-net/plans/unotes-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unotes-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unotes-net/rules/unotes-net-rules.yml
  title: ''
  type: Spectral
  url: rules/unotes-net-rules.yml
- group: design
  href: https://artifacts.apis.io/unotes-net/vocabulary/unotes-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unotes-net-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/unotes-net/security/unotes-net-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/unotes-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unotes-net/authentication/unotes-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unotes-net-authentication.yml
- group: design
  href: https://artifacts.apis.io/unotes-net/errors/unotes-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unotes-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unotes-net/conformance/unotes-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unotes-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unotes-net/llms/unotes-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unotes-net-llms.txt
- group: auth
  href: https://artifacts.apis.io/unotes-net/well-known/unotes-net-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unotes-net-security.txt
- group: auth
  href: https://artifacts.apis.io/unotes-net/well-known/unotes-net-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unotes-net-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/unotes-net/well-known/unotes-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unotes-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/unotes-net/hosts/unotes-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unotes-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/unotes-net/vendors/unotes-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unotes-net-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unotes.net/
- group: start
  title: ''
  type: SignUp
  url: https://unotes.net/signup?callbackUrl=/
- group: commercial
  title: ''
  type: Pricing
  url: https://unotes.net/docs/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.unotes.net/
- group: start
  title: ''
  type: GettingStarted
  url: https://unotes.net/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://unotes.net/llms.txt
- group: auth
  href: https://artifacts.apis.io/unotes-net/security/unotes-net-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unotes-net-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unotes-net/security/unotes-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unotes-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unotes.net/
- group: docs
  title: ''
  type: Documentation
  url: https://unotes.net/docs
- group: operate
  title: ''
  type: Support
  url: https://unotes.net/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unotes.net/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unotes.net/terms
- group: company
  title: ''
  type: About
  url: https://unotes.net/about
created: '2026-11-28'
description: uNotes is a student study platform by Devino (Ottawa, Canada) that enables students to share and discover past exams, assignments, lab reports, and lecture notes. It offers AI-powered tools such as chat, quiz and flashcard generation, and integrates with popular study apps. Over 1.7 million documents are available across many schools, and the service provides free browsing with optional premium features.
image: https://unotes.net/og.png
json_schemas:
- name: FinalGradeResult
  property_count: 0
  slug: unotes-net-final-grade-result
layout: provider
modified: '2026-11-28'
name: uNotes
nav: Providers
network: true
overview: 'uNotes publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Free tools API. Tagged areas include Education, Student Platform, Artificial Intelligence, Notes, and Community.


  The uNotes catalog on APIs.io includes 1 Spectral governance ruleset.


  uNotes'' developer surface includes authentication, signup flow, pricing, getting-started guide, API reference, documentation, support, and 22 more developer resources.'
plans:
- name: uNotes Plans Pricing
  plan_count: 7
  slug: unotes-net-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: uNotes API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: unotes-net-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 18.4
      score: 29.8
      weight: 0.15
    base: 50.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.2
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 53.3
    developer_ergonomics: 53.5
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: uNotes Authentication
  slug: unotes-net-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: uNotes Domain Security
  slug: unotes-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: uNotes Vulnerability Disclosure
  slug: unotes-net-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: unotes-net
tags:
- Education
- Student Platform
- Artificial Intelligence
- Notes
- Community
website: https://unotes.net/
---
