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
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 34
  human_in_the_loop: 3
  name: nvoke Agentic Access
  operation_count: 55
  slug: nvoke-run-agentic-access
  summary_line: 55 operations · 34 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.nvoke.run
  baseurl_source: declared
  description: The Account API from nvoke — 5 operation(s) for account.
  name: nvoke Account API
  slug: nvoke-run-account-api
- baseURL: https://api.nvoke.run
  baseurl_source: declared
  description: The Agents API from nvoke — 2 operation(s) for agents.
  name: nvoke Agents API
  slug: nvoke-run-agents-api
- baseURL: https://api.nvoke.run
  baseurl_source: declared
  description: The API keys API from nvoke — 2 operation(s) for api keys.
  name: nvoke API keys API
  slug: nvoke-run-api-keys-api
- baseURL: https://api.nvoke.run
  baseurl_source: declared
  description: The Drops API from nvoke — 3 operation(s) for drops.
  name: nvoke Drops API
  slug: nvoke-run-drops-api
- baseURL: https://api.nvoke.run
  baseurl_source: declared
  description: The Leads API from nvoke — 7 operation(s) for leads.
  name: nvoke Leads API
  slug: nvoke-run-leads-api
- baseURL: https://api.nvoke.run
  baseurl_source: declared
  description: The Meta API from nvoke — 2 operation(s) for meta.
  name: nvoke Meta API
  slug: nvoke-run-meta-api
- baseURL: https://api.nvoke.run
  baseurl_source: declared
  description: The Privacy API from nvoke — 1 operation(s) for privacy.
  name: nvoke Privacy API
  slug: nvoke-run-privacy-api
- baseURL: https://api.nvoke.run
  baseurl_source: declared
  description: The Searches API from nvoke — 4 operation(s) for searches.
  name: nvoke Searches API
  slug: nvoke-run-searches-api
- baseURL: https://api.nvoke.run
  baseurl_source: declared
  description: The Tools API from nvoke — 3 operation(s) for tools.
  name: nvoke Tools API
  slug: nvoke-run-tools-api
- baseURL: https://api.nvoke.run
  baseurl_source: declared
  description: The Webhooks API from nvoke — 4 operation(s) for webhooks.
  name: nvoke Webhooks API
  slug: nvoke-run-webhooks-api
artifact_total: 20
asyncapis:
- description: ''
  name: Nvoke Run Webhooks
  slug: nvoke-run-webhooks
common:
- group: other
  href: https://artifacts.apis.io/nvoke-run/capabilities/nvoke-run-capability-edges.yml
  title: nvoke Business Capability Map
  type: CapabilityMap
  url: capabilities/nvoke-run-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nvoke-run/agentic-access/nvoke-run-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nvoke-run-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nvoke-run/plans/nvoke-run-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nvoke-run-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nvoke-run/rules/nvoke-run-rules.yml
  title: ''
  type: Spectral
  url: rules/nvoke-run-rules.yml
- group: design
  href: https://artifacts.apis.io/nvoke-run/json-ld/nvoke-run-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nvoke-run-context.jsonld
- group: design
  href: https://artifacts.apis.io/nvoke-run/vocabulary/nvoke-run-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nvoke-run-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nvoke-run/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nvoke-run/asyncapi/nvoke-run-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/nvoke-run-webhooks.yml
- group: design
  href: https://artifacts.apis.io/nvoke-run/data-model/nvoke-run-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nvoke-run-data-model.yml
- group: design
  href: https://artifacts.apis.io/nvoke-run/conventions/nvoke-run-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nvoke-run-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nvoke-run/authentication/nvoke-run-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nvoke-run-authentication.yml
- group: design
  href: https://artifacts.apis.io/nvoke-run/errors/nvoke-run-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nvoke-run-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nvoke-run/conformance/nvoke-run-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nvoke-run-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nvoke-run/llms/nvoke-run-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nvoke-run-llms.txt
- group: agent
  href: https://artifacts.apis.io/nvoke-run/well-known/nvoke-run-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nvoke-run-well-known.yml
- group: other
  href: https://artifacts.apis.io/nvoke-run/hosts/nvoke-run-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nvoke-run-hosts.yml
- group: other
  href: https://artifacts.apis.io/nvoke-run/vendors/nvoke-run-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nvoke-run-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nvoke.run/terms
- group: start
  title: ''
  type: SignUp
  url: https://nvoke.run/sign-up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nvoke.run/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://nvoke.run/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://nvoke.run/docs
- group: auth
  href: https://artifacts.apis.io/nvoke-run/security/nvoke-run-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nvoke-run-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nvoke.run/
created: '2026-11-20'
description: nvoke provides a service to find companies and verify email addresses by reading their websites and checking mail servers. It offers a browser-based tool and a desktop application for Windows, macOS, and Linux, allowing users to obtain accurate, working email contacts without installing extensions. The platform emphasizes privacy and security while delivering reliable contact data for sales and outreach.
image: https://nvoke.run/opengraph-image?f3155e1c64c649ae
jsonld:
- class_count: 1
  name: Nvoke Run Context
  property_count: 2
  slug: nvoke-run-context
layout: provider
modified: '2026-11-20'
name: nvoke
nav: Providers
network: true
overview: 'nvoke publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Account API, Agents API, API keys API, and 7 more. Tagged areas include Company, Email Verification, Data Enrichment, Software-as-a-Service, and Privacy.


  The nvoke catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  nvoke''s developer surface includes authentication, signup flow, pricing, API reference, and 20 more developer resources.'
plans:
- name: nvoke Plans Pricing
  plan_count: 6
  slug: nvoke-run-plans-pricing
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: nvoke API Rules
  rule_count: 52
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 6
  slug: nvoke-run-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.0
  coverage:
    artifact_dirs: 24
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 65.0
    developer_ergonomics: 20.3
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: nvoke Authentication
  slug: nvoke-run-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: nvoke Domain Security
  slug: nvoke-run-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: nvoke-run-draft-openers
  slug: nvoke-run-draft-openers
  url: https://artifacts.apis.io/nvoke-run/skills/nvoke-run-draft-openers.md
- name: nvoke-run-manage-site-profile
  slug: nvoke-run-manage-site-profile
  url: https://artifacts.apis.io/nvoke-run/skills/nvoke-run-manage-site-profile.md
- name: nvoke-run-manage-webhooks
  slug: nvoke-run-manage-webhooks
  url: https://artifacts.apis.io/nvoke-run/skills/nvoke-run-manage-webhooks.md
slug: nvoke-run
tags:
- Company
- Email Verification
- Data Enrichment
- Software-as-a-Service
- Privacy
website: https://nvoke.run/
---
