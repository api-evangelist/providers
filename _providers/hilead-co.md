---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Lead generation and outreach platform API
  name: Hilead API
  slug: hilead-api
artifact_total: 3
common:
- group: build
  href: https://artifacts.apis.io/hilead-co/integrations/hilead-co-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hilead-co-integration-edges.yml
- group: start
  title: ''
  type: Login
  url: https://app.hilead.co/login
- group: commercial
  href: https://artifacts.apis.io/hilead-co/plans/hilead-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hilead-co-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hilead-co/changelog/hilead-co-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hilead-co-changelog.yml
- group: agent
  href: https://artifacts.apis.io/hilead-co/llms/hilead-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hilead-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/hilead-co/well-known/hilead-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hilead-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/hilead-co/hosts/hilead-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hilead-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/hilead-co/vendors/hilead-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hilead-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hilead.co/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://support.hilead.co/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.hilead.co
- group: auth
  title: ''
  type: Security
  url: https://hilead.co/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hilead.co/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://hilead.co/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://hilead.co/guides
- group: docs
  title: ''
  type: APIReference
  url: https://hilead.co/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://hilead.co/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hilead
- group: auth
  href: https://artifacts.apis.io/hilead-co/security/hilead-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hilead-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hilead.co/
- group: company
  title: ''
  type: Blog
  url: https://hilead.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://hilead.co/pricing
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/hilead/hilead-cursor-plugin
coverage:
  checked: '2026-12-03'
  detail: OpenAPI spec URLs on app.hilead.co redirect to a login page, and the site serves only a JavaScript-rendered front end with no static spec.
  evidence:
  - status: 307
    url: https://app.hilead.co/openapi.json
  reason: partner-login
  state: gated
created: '2026-11-11'
description: Hilead offers a comprehensive B2B prospecting platform that enables users to build targeted audiences, analyze buying signals, and automate outreach across email and LinkedIn. The service combines AI‑driven lead enrichment, multi‑channel sequencing, and real‑time analytics to help sales teams identify, engage, and convert prospects efficiently. sequences. The service enables selecting profiles, exporting CSVs, crafting sequences, and launching campaigns without needing a separate account, offering an all‑in‑one solution for lead generation and outreach.
image: https://hilead.co/opengraph-image.png?opengraph-image.25aicl88jdw34.png
layout: provider
modified: '2026-12-05'
name: Hilead
nav: Providers
network: true
overview: 'Hilead is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Lead Generation, Email Marketing, LinkedIn Outreach, and Software-as-a-Service.


  Hilead''s developer surface includes changelog, support, documentation, getting-started guide, API reference, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Hilead Plans Pricing
  plan_count: 4
  slug: hilead-co-plans-pricing
random_paper: 30
score:
  band: thin
  composite: 33.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 32.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.61
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 42.9
  previous_composite: 33.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hilead-co/hilead-co-2026-12-08T214657.png
security:
- kind: domain-security
  name: Hilead Domain Security
  slug: hilead-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: hilead-co
tags:
- B2B
- Lead Generation
- Email Marketing
- LinkedIn Outreach
- Software-as-a-Service
- Company
website: https://hilead.co/
---
