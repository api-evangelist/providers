---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.flowtel.ai/security
- group: auth
  href: https://artifacts.apis.io/flowtel/well-known/flowtel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flowtel-security.txt
- group: auth
  href: https://artifacts.apis.io/flowtel/well-known/flowtel-flowtel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flowtel-flowtel-security.txt
- group: agent
  href: https://artifacts.apis.io/flowtel/well-known/flowtel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flowtel-well-known.yml
- group: other
  href: https://artifacts.apis.io/flowtel/hosts/flowtel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flowtel-hosts.yml
- group: build
  href: https://artifacts.apis.io/flowtel/integrations/flowtel-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/flowtel-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/flowtel/vendors/flowtel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flowtel-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://flowtel.ai/guides
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Flowtel
- group: company
  title: ''
  type: Website
  url: https://www.flowtel.ai/
- group: company
  title: ''
  type: Blog
  url: https://www.flowtel.ai/articles
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flowtel.ai/
- group: auth
  title: ''
  type: Security
  url: https://www.flowtel.ai/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.flowtel.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flowtel.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flowtel-ai/
- group: auth
  href: https://artifacts.apis.io/flowtel/security/flowtel-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/flowtel-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/flowtel/security/flowtel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flowtel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flowtel/security/flowtel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flowtel-domain-security.yml
created: '2026-12-16'
description: Flowtel is a Y Combinator-backed company building the AI operating layer for hospitality. Its products are Lila, an AI voice agent that answers guest calls around the clock and books directly into live inventory; Flowshift, for shift scheduling, tasks, inventory and restaurant reservations; Hotel OS, which sits on top of an existing property management system (PMS) and tracks every guest request to verified completion; and Management Company OS, a portfolio view that ranks properties by what needs attention. Flowtel also runs forward-deployed engineering engagements that put custom AI into production within 30 days, and integrates with PMS, CRS, telephony, POS, dining, payments and back-office systems such as Oracle OPERA, Mews, Cloudbeds, Apaleo, Twilio and Toast. No public developer API or documentation is advertised on its site.
image: https://flowtel.ai/og-image.jpg
layout: provider
modified: '2026-12-16'
name: Flowtel
nav: Providers
network: true
overview: 'Flowtel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hospitality, Hotels, Artificial Intelligence, and Voice AI.


  Flowtel''s developer surface includes documentation, engineering blog, and 17 more developer resources.'
plans:
- name: Flowtel Plans Pricing
  plan_count: 0
  slug: flowtel-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Flowtel Rate Limits
  slug: flowtel-rate-limits
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 17.9
      score: 25.4
      weight: 0.15
    base: 16.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.94
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.5
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Flowtel Domain Security
  slug: flowtel-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Flowtel Vulnerability Disclosure
  slug: flowtel-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Flowtel Trust Center
  slug: flowtel-trust-center
  summary_line: SOC 2, PCI DSS
slug: flowtel
tags:
- Company
- Hospitality
- Hotels
- Artificial Intelligence
- Voice AI
- AI Agents
- Property Management
- Y Combinator
website: https://www.flowtel.ai/
---
