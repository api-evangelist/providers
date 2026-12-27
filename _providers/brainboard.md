---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/brainboard/plans/brainboard-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brainboard-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/brainboard/llms/brainboard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brainboard-llms.txt
- group: auth
  href: https://artifacts.apis.io/brainboard/well-known/brainboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brainboard-security.txt
- group: auth
  href: https://artifacts.apis.io/brainboard/well-known/brainboard-roadmap-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brainboard-roadmap-security.txt
- group: auth
  href: https://artifacts.apis.io/brainboard/well-known/brainboard-brainboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brainboard-brainboard-security.txt
- group: auth
  href: https://artifacts.apis.io/brainboard/well-known/brainboard-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brainboard-app-security.txt
- group: auth
  href: https://artifacts.apis.io/brainboard/well-known/brainboard-api-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/brainboard-api-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/brainboard/well-known/brainboard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/brainboard-well-known.yml
- group: other
  href: https://artifacts.apis.io/brainboard/hosts/brainboard-hosts.yml
  title: ''
  type: Hosts
  url: hosts/brainboard-hosts.yml
- group: other
  href: https://artifacts.apis.io/brainboard/vendors/brainboard-vendors.yml
  title: ''
  type: Vendors
  url: vendors/brainboard-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brainboard.co/legal/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.brainboard.co/resources/security
- group: operate
  title: ''
  type: Roadmap
  url: https://roadmap.brainboard.co/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brainboard.co/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brainboard.co/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.brainboard.co/company/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.brainboard.co/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.brainboard.co/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.brainboard.co/getting-started/llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.brainboard.co/
- group: auth
  href: https://artifacts.apis.io/brainboard/security/brainboard-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/brainboard-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/brainboard/security/brainboard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brainboard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.brainboard.co
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.brainboard.co
  reason: no-developer-program
  state: none
created: '2026-12-11'
description: Brainboard provides a cloud infrastructure management platform that enables teams to design, visualize, and automate cloud architectures. The solution offers real‑time collaboration, compliance checks, cost optimization, and disaster‑recovery planning across major cloud providers, helping organizations streamline operations and maintain high availability.
image: https://cdn.prod.website-files.com/65804fa74751b18ff1417299/6588b40b928091ed17607e2f_Brainboard%20-%20Open%20Graph.png
layout: provider
modified: '2026-12-11'
name: Brainboard
nav: Providers
network: true
overview: 'Brainboard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Management, Infrastructure as Code, Terraform, Multi-Cloud, and DevOps.


  Brainboard''s developer surface includes pricing, changelog, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: Brainboard Plans Pricing
  plan_count: 3
  slug: brainboard-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 25.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.74
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 28.6
  previous_composite: 26.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Brainboard Domain Security
  slug: brainboard-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Brainboard Vulnerability Disclosure
  slug: brainboard-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: brainboard
tags:
- Cloud Management
- Infrastructure as Code
- Terraform
- Multi-Cloud
- DevOps
- Enterprise Architecture
website: https://www.brainboard.co
---
