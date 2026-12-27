---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: HairDora Agentic Access
  operation_count: 22
  slug: hairdora-com-agentic-access
  summary_line: 22 operations · 12 acting
api_count: 1
apis:
- baseURL: https://api.hairdora.com
  baseurl_source: declared
  description: The Appointments API from HairDora — 2 operation(s) for appointments.
  name: HairDora Appointments API
  slug: hairdora-com-appointments-api
- baseURL: https://api.hairdora.com
  baseurl_source: declared
  description: The Clients API from HairDora — 2 operation(s) for clients.
  name: HairDora Clients API
  slug: hairdora-com-clients-api
- baseURL: https://api.hairdora.com
  baseurl_source: declared
  description: The Keys API from HairDora — 1 operation(s) for keys.
  name: HairDora Keys API
  slug: hairdora-com-keys-api
- baseURL: https://api.hairdora.com
  baseurl_source: declared
  description: The Salons API from HairDora — 2 operation(s) for salons.
  name: HairDora Salons API
  slug: hairdora-com-salons-api
- baseURL: https://api.hairdora.com
  baseurl_source: declared
  description: The Services API from HairDora — 2 operation(s) for services.
  name: HairDora Services API
  slug: hairdora-com-services-api
- baseURL: https://api.hairdora.com
  baseurl_source: declared
  description: The Webhook subscriptions API from HairDora — 2 operation(s) for webhook subscriptions.
  name: HairDora Webhook subscriptions API
  slug: hairdora-com-webhook-subscriptions-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/hairdora-com/capabilities/hairdora-com-capability-edges.yml
  title: HairDora Business Capability Map
  type: CapabilityMap
  url: capabilities/hairdora-com-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hairdora.com/en/terms-and-conditions/
- group: agent
  href: https://artifacts.apis.io/hairdora-com/agentic-access/hairdora-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hairdora-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hairdora-com/plans/hairdora-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hairdora-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hairdora-com/rules/hairdora-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hairdora-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hairdora-com/vocabulary/hairdora-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hairdora-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hairdora-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/hairdora-com/cli/hairdora-com-cli.yml
  title: ''
  type: CLI
  url: cli/hairdora-com-cli.yml
- group: design
  href: https://artifacts.apis.io/hairdora-com/errors/hairdora-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hairdora-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hairdora-com/conformance/hairdora-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hairdora-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hairdora-com/llms/hairdora-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hairdora-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/hairdora-com/well-known/hairdora-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hairdora-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hairdora-com/hosts/hairdora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hairdora-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hairdora-com/vendors/hairdora-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hairdora-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/hairdora-com/packages/hairdora-com-packages.yml
  title: ''
  type: SDKs
  url: packages/hairdora-com-packages.yml
- group: build
  href: https://artifacts.apis.io/hairdora-com/packages/hairdora-com-packages.yml
  title: ''
  type: Packages
  url: packages/hairdora-com-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hairdora.com/ar/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.hairdora.com/status
- group: docs
  title: ''
  type: APIReference
  url: https://www.hairdora.com/api/
- group: auth
  href: https://artifacts.apis.io/hairdora-com/authentication/hairdora-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hairdora-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hairdora-com/security/hairdora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hairdora-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hairdora.com/en/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.hairdora.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://www.hairdora.com/docs/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hairdora.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.hairdora.com/blog/en/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hairdora.com/en/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hairdora.com/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.hairdora.com/contact/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hairdora.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://hairdora.com/.well-known/skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.hairdora.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.hairdora.com/.well-known/skills/index.json
created: '2026-11-10'
description: HairDora provides modern hair salon management software, enabling salons to manage appointments, clients, staff, inventory, and payments in one integrated platform. The solution offers online booking, point‑of‑sale, marketing tools, and analytics to streamline salon operations and improve customer experience across multiple locations.
image: https://www.imagelato.com/images/og-hairdora-en-38a88e0e.jpg
layout: provider
modified: '2026-11-10'
name: HairDora
nav: Providers
network: true
overview: 'HairDora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Appointments API, Clients API, Keys API, and 3 more. Tagged areas include Salon, Software, Management, Booking, and Hair.


  The HairDora catalog on APIs.io includes 1 Spectral governance ruleset.


  HairDora''s developer surface includes CLI, API reference, authentication, documentation, getting-started guide, engineering blog, pricing, and 26 more developer resources.'
plans:
- name: HairDora Plans Pricing
  plan_count: 1
  slug: hairdora-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: HairDora API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: hairdora-com-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.87
  coverage:
    artifact_dirs: 24
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 54.3
    developer_ergonomics: 73.8
    discoverability: 83.9
    operational_transparency: 14.3
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hairdora-com/hairdora-com-2026-12-08T213743.png
security:
- kind: authentication
  name: HairDora Authentication
  slug: hairdora-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: HairDora Domain Security
  slug: hairdora-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: hairdora-com-create-appointment
  slug: hairdora-com-create-appointment
  url: https://artifacts.apis.io/hairdora-com/skills/hairdora-com-create-appointment.md
- name: hairdora-com-manage-service
  slug: hairdora-com-manage-service
  url: https://artifacts.apis.io/hairdora-com/skills/hairdora-com-manage-service.md
slug: hairdora-com
tags:
- Salon
- Software
- Management
- Booking
- Hair
website: https://www.hairdora.com/en/
---
