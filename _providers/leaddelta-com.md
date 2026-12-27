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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: LeadDelta provides a LinkedIn CRM API (no public machine-readable spec found).
  name: LeadDelta API
  slug: leaddelta-api
artifact_total: 4
common:
- group: docs
  title: ''
  type: Documentation
  url: https://help.leaddelta.com/
- group: commercial
  href: https://artifacts.apis.io/leaddelta-com/plans/leaddelta-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/leaddelta-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/leaddelta-com/conventions/leaddelta-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/leaddelta-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/leaddelta-com/security/leaddelta-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/leaddelta-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/leaddelta-com/llms/leaddelta-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leaddelta-com-llms.txt
- group: other
  href: https://artifacts.apis.io/leaddelta-com/hosts/leaddelta-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leaddelta-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/leaddelta-com/vendors/leaddelta-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leaddelta-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leaddelta.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.leaddelta.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leaddelta.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://leaddelta.com/releases
- group: start
  title: ''
  type: GettingStarted
  url: https://help.leaddelta.com/en/article/onboarding-leaddelta-manual-1ah5tl2/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LeadDelta
- group: auth
  href: https://artifacts.apis.io/leaddelta-com/security/leaddelta-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leaddelta-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leaddelta-com/security/leaddelta-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leaddelta-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leaddelta.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://leaddelta.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://help.leaddelta.com/en/
- group: company
  title: ''
  type: Blog
  url: https://leaddelta.com/blog
coverage:
  checked: '2026-11-15'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec was found despite probing known endpoints.
  evidence:
  - status: 404
    url: https://api.leaddelta.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: LeadDelta provides a LinkedIn CRM with an AI-powered inbox, enabling teams to pool connections, surface warm introductions, and turn their professional network into a sales pipeline. The platform serves over 40,000 professionals, offering features such as team collaboration, automated outreach, and integration with LinkedIn and other tools.
image: https://leaddelta.com/og/leaddelta-linkedin-crm-ai-inbox-for-teams.webp
layout: provider
modified: '2026-11-15'
name: LeadDelta
nav: Providers
network: true
overview: 'LeadDelta is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CRM, LinkedIn, Artificial Intelligence, Sales, and Collaboration.


  LeadDelta''s developer surface includes documentation, changelog, getting-started guide, pricing, support, engineering blog, and 13 more developer resources.'
plans:
- name: LeadDelta Plans Pricing
  plan_count: 1
  slug: leaddelta-com-plans-pricing
random_paper: 12
score:
  band: thin
  composite: 26.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 26.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.89
  coverage:
    artifact_dirs: 14
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 42.9
  previous_composite: 26.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leaddelta-com/leaddelta-com-2026-12-08T224117.png
security:
- kind: domain-security
  name: LeadDelta Domain Security
  slug: leaddelta-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LeadDelta Vulnerability Disclosure
  slug: leaddelta-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: leaddelta-com
tags:
- CRM
- LinkedIn
- Artificial Intelligence
- Sales
- Collaboration
website: https://leaddelta.com/
---
