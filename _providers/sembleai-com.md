---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    consent_identity: false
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sembleai-com/plans/sembleai-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sembleai-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sembleai-com/hosts/sembleai-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sembleai-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/sembleai-com/integrations/sembleai-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sembleai-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sembleai-com/vendors/sembleai-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sembleai-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sembleai-com/security/sembleai-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sembleai-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sembleai.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sembleai.com/pricing.html
- group: company
  title: ''
  type: Blog
  url: https://www.sembleai.com/blog.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sembleai.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sembleai.com/terms/
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.sembleai.com/security.html
- group: start
  title: ''
  type: Login
  url: https://app.sembleai.com
- group: operate
  title: ''
  type: Support
  url: https://www.sembleai.com/faq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sembleai/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/SembleAI
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SembleAI
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sembleai.com/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.sembleai.com/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://www.sembleai.com/security.html
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.sembleai.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Semble (Semble AI, Inc.) is AI takeoff, design and field-work software for integrators and the trades - security, access control, fire alarm, low voltage and AV, electrical, HVAC and general contractors. It counts symbols and measures runs across PDF and DWG plan sets, places devices and checks camera coverage, produces wiring, riser and rack diagrams, builds bills of materials exportable to Excel or CSV, and manages installation tasks, site walks and closeout reports from the drawings. An in-app Agent automates drawing work, and an MCP connector lets Claude, ChatGPT, Copilot and Perplexity read and act on Semble projects and tasks; its connection details are shown only inside the logged-in app. Backed by Y Combinator.
image: https://www.sembleai.com/favicon.ico
layout: provider
modified: '2026-12-23'
name: Semble
nav: Providers
network: true
overview: 'Semble is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Takeoff, Estimating, and Field Service Management.


  Semble''s developer surface includes pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: Semble Plans Pricing
  plan_count: 4
  slug: sembleai-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Semble Rate Limits
  slug: sembleai-com-rate-limits
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    base: 20.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Semble Domain Security
  slug: sembleai-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sembleai-com
tags:
- Company
- Construction
- Takeoff
- Estimating
- Field Service Management
- Artificial Intelligence
- MCP
- Security Integrators
website: https://www.sembleai.com
---
