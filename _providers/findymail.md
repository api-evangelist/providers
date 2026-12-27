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
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Findymail Agentic Access
  operation_count: 36
  slug: findymail-agentic-access
  summary_line: 36 operations · 13 acting
api_count: 1
apis:
- baseURL: https://app.findymail.com
  baseurl_source: declared
  description: The Contacts API from Findymail — 3 operation(s) for contacts.
  name: Findymail Contacts API
  slug: findymail-contacts-api
- baseURL: https://app.findymail.com
  baseurl_source: declared
  description: The Email Finder API from Findymail — 3 operation(s) for email finder.
  name: Findymail Email Finder API
  slug: findymail-email-finder-api
- baseURL: https://app.findymail.com
  baseurl_source: declared
  description: The Email Verifier API from Findymail — 1 operation(s) for email verifier.
  name: Findymail Email Verifier API
  slug: findymail-email-verifier-api
- baseURL: https://app.findymail.com
  baseurl_source: declared
  description: APIs for managing excluded websites from Intellimatch searches
  name: Findymail Exclusion Lists API
  slug: findymail-exclusion-lists-api
- baseURL: https://app.findymail.com
  baseurl_source: declared
  description: The Intellimatch API from Findymail — 4 operation(s) for intellimatch.
  name: Findymail Intellimatch API
  slug: findymail-intellimatch-api
- baseURL: https://app.findymail.com
  baseurl_source: declared
  description: The Misc API from Findymail — 3 operation(s) for misc.
  name: Findymail Misc API
  slug: findymail-misc-api
- baseURL: https://app.findymail.com
  baseurl_source: declared
  description: The Phone Finder API from Findymail — 1 operation(s) for phone finder.
  name: Findymail Phone Finder API
  slug: findymail-phone-finder-api
- baseURL: https://app.findymail.com
  baseurl_source: declared
  description: The Signals API from Findymail — 4 operation(s) for signals.
  name: Findymail Signals API
  slug: findymail-signals-api
- baseURL: https://app.findymail.com
  baseurl_source: declared
  description: The Technologies API from Findymail — 2 operation(s) for technologies.
  name: Findymail Technologies API
  slug: findymail-technologies-api
- baseURL: https://app.findymail.com
  baseurl_source: declared
  description: The Usage API from Findymail — 3 operation(s) for usage.
  name: Findymail Usage API
  slug: findymail-usage-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/findymail/capabilities/findymail-capability-edges.yml
  title: Findymail Business Capability Map
  type: CapabilityMap
  url: capabilities/findymail-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/findymail/agentic-access/findymail-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/findymail-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/findymail/rules/findymail-rules.yml
  title: ''
  type: Spectral
  url: rules/findymail-rules.yml
- group: design
  href: https://artifacts.apis.io/findymail/vocabulary/findymail-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/findymail-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/findymail/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/findymail/errors/findymail-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/findymail-problem-types.yml
- group: design
  href: https://artifacts.apis.io/findymail/conformance/findymail-conformance.yml
  title: ''
  type: Conformance
  url: conformance/findymail-conformance.yml
- group: agent
  href: https://artifacts.apis.io/findymail/llms/findymail-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/findymail-llms.txt
- group: agent
  href: https://artifacts.apis.io/findymail/well-known/findymail-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/findymail-well-known.yml
- group: other
  href: https://artifacts.apis.io/findymail/hosts/findymail-hosts.yml
  title: ''
  type: Hosts
  url: hosts/findymail-hosts.yml
- group: other
  href: https://artifacts.apis.io/findymail/vendors/findymail-vendors.yml
  title: ''
  type: Vendors
  url: vendors/findymail-vendors.yml
- group: auth
  href: https://artifacts.apis.io/findymail/authentication/findymail-authentication.yml
  title: ''
  type: Authentication
  url: authentication/findymail-authentication.yml
- group: auth
  href: https://artifacts.apis.io/findymail/security/findymail-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/findymail-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://findymail.com/
- group: docs
  title: ''
  type: Documentation
  url: https://app.findymail.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://app.findymail.com/docs/openapi.yaml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.findymail.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.findymail.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.findymail.com/privacy-policy/
created: '2026-11-15'
description: Findymail provides an Email Finder and B2B Data Platform that delivers real‑time, verified email addresses, phone numbers, and company information. Their service combines email discovery and verification in a single step, guaranteeing under 5% bounce rates or a refund. The platform offers AI‑powered lead generation, intent signals, CRM enrichment, and integrations, targeting sales, marketing, and revenue operations teams. Users can start for free and access a comprehensive API documentation site for developers.
layout: provider
modified: '2026-11-15'
name: Findymail
nav: Providers
network: true
overview: 'Findymail publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Contacts API, Email Finder API, Email Verifier API, and 7 more. Tagged areas include Company, Email Finder, B2B Data, and Lead Generation.


  The Findymail catalog on APIs.io includes 1 Spectral governance ruleset.


  Findymail''s developer surface includes authentication, documentation, API reference, pricing, and 15 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Findymail API Rules
  rule_count: 50
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 3
  slug: findymail-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.8
  coverage:
    artifact_dirs: 17
    catalog_earned: 35.8
    catalog_earned_first_party: 0.0
    catalog_gap: 79.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 56.2
    developer_ergonomics: 29.7
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Findymail Authentication
  slug: findymail-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Findymail Domain Security
  slug: findymail-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: findymail-find-email
  slug: findymail-find-email
  url: https://artifacts.apis.io/findymail/skills/findymail-find-email.md
- name: findymail-manage-contact-lists
  slug: findymail-manage-contact-lists
  url: https://artifacts.apis.io/findymail/skills/findymail-manage-contact-lists.md
- name: findymail-reverse-email-company-employees
  slug: findymail-reverse-email-company-employees
  url: https://artifacts.apis.io/findymail/skills/findymail-reverse-email-company-employees.md
- name: findymail-technologies-search-and-lookup
  slug: findymail-technologies-search-and-lookup
  url: https://artifacts.apis.io/findymail/skills/findymail-technologies-search-and-lookup.md
slug: findymail
tags:
- Company
- Email Finder
- B2B Data
- Lead Generation
website: https://findymail.com/
---
