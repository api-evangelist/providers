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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: DodoDentist Agentic Access
  operation_count: 18
  slug: dododentist-com-agentic-access
  summary_line: 18 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.dododentist.com
  baseurl_source: declared
  description: The Appointments API from DodoDentist — 2 operation(s) for appointments.
  name: DodoDentist Appointments API
  slug: dododentist-com-appointments-api
- baseURL: https://api.dododentist.com
  baseurl_source: declared
  description: The Clinics API from DodoDentist — 1 operation(s) for clinics.
  name: DodoDentist Clinics API
  slug: dododentist-com-clinics-api
- baseURL: https://api.dododentist.com
  baseurl_source: declared
  description: The Invoices API from DodoDentist — 1 operation(s) for invoices.
  name: DodoDentist Invoices API
  slug: dododentist-com-invoices-api
- baseURL: https://api.dododentist.com
  baseurl_source: declared
  description: The Patients API from DodoDentist — 2 operation(s) for patients.
  name: DodoDentist Patients API
  slug: dododentist-com-patients-api
- baseURL: https://api.dododentist.com
  baseurl_source: declared
  description: The Payments API from DodoDentist — 1 operation(s) for payments.
  name: DodoDentist Payments API
  slug: dododentist-com-payments-api
- baseURL: https://api.dododentist.com
  baseurl_source: declared
  description: The Treatments API from DodoDentist — 1 operation(s) for treatments.
  name: DodoDentist Treatments API
  slug: dododentist-com-treatments-api
- baseURL: https://api.dododentist.com
  baseurl_source: declared
  description: The Webhook subscriptions API from DodoDentist — 2 operation(s) for webhook subscriptions.
  name: DodoDentist Webhook subscriptions API
  slug: dododentist-com-webhook-subscriptions-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/dododentist-com/capabilities/dododentist-com-capability-edges.yml
  title: DodoDentist Business Capability Map
  type: CapabilityMap
  url: capabilities/dododentist-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dododentist-com/agentic-access/dododentist-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dododentist-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dododentist-com/plans/dododentist-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dododentist-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dododentist-com/rules/dododentist-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dododentist-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dododentist-com/vocabulary/dododentist-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dododentist-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dododentist-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/dododentist-com/cli/dododentist-com-cli.yml
  title: ''
  type: CLI
  url: cli/dododentist-com-cli.yml
- group: design
  href: https://artifacts.apis.io/dododentist-com/errors/dododentist-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dododentist-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dododentist-com/conformance/dododentist-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dododentist-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dododentist-com/llms/dododentist-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dododentist-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/dododentist-com/well-known/dododentist-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dododentist-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dododentist-com/hosts/dododentist-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dododentist-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dododentist-com/vendors/dododentist-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dododentist-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/dododentist-com/packages/dododentist-com-packages.yml
  title: ''
  type: SDKs
  url: packages/dododentist-com-packages.yml
- group: build
  href: https://artifacts.apis.io/dododentist-com/packages/dododentist-com-packages.yml
  title: ''
  type: Packages
  url: packages/dododentist-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.dododentist.com/en/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.dododentist.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.dododentist.com/en/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dododentist.com/en/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dododentist.com/docs/en/
- group: company
  title: ''
  type: Blog
  url: https://www.dododentist.com/blog/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.dododentist.com</span
- group: docs
  title: ''
  type: APIReference
  url: https://www.dododentist.com/api/
- group: auth
  href: https://artifacts.apis.io/dododentist-com/authentication/dododentist-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dododentist-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dododentist-com/security/dododentist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dododentist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dododentist.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dododentist.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://dododentist.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.dododentist.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.dododentist.com/.well-known/skills/index.json
created: '2026-11-06'
description: DodoDentist provides modern dental practice management software that streamlines appointments, patient records, treatment planning, billing, and reporting for dental clinics. The cloud‑based platform integrates scheduling, electronic health records, invoicing, and analytics, helping practices improve efficiency and patient care.
finops:
- has_sources: true
  method: derived
  name: DodoDentist Finops
  primary_unit: subscription
  service_category: ''
  slug: dododentist-com-finops
  template: false
image: https://www.imagelato.com/images/og-dododentist-en-46b51d15.jpg
layout: provider
modified: '2026-11-06'
name: DodoDentist
nav: Providers
network: true
overview: 'DodoDentist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Appointments API, Clinics API, Invoices API, and 4 more. Tagged areas include Dental, Software, Software-as-a-Service, Practice Management, and Healthcare.


  The DodoDentist catalog on APIs.io includes 1 Spectral governance ruleset.


  DodoDentist''s developer surface includes CLI, pricing, documentation, engineering blog, API reference, authentication, and 24 more developer resources.'
plans:
- name: DodoDentist Plans Pricing
  plan_count: 4
  slug: dododentist-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: DodoDentist API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: dododentist-com-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.72
      facet: regulatory
      mean: 12.1
      score: 16.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.56
  coverage:
    artifact_dirs: 27
    catalog_earned: 57.8
    catalog_earned_first_party: 12.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 54.8
    developer_ergonomics: 57.4
    discoverability: 83.9
    operational_transparency: 14.3
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: DodoDentist Authentication
  slug: dododentist-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: DodoDentist Domain Security
  slug: dododentist-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-appointments
  slug: dododentist-com-get-appointments
  url: https://artifacts.apis.io/dododentist-com/skills/dododentist-com-get-appointments.md
slug: dododentist-com
tags:
- Dental
- Software
- Software-as-a-Service
- Practice Management
- Healthcare
website: https://dododentist.com/
---
