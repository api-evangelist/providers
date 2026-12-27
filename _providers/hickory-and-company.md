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
api_count: 0
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/hickory-and-company/conformance/hickory-and-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hickory-and-company-conformance.yml
- group: other
  href: https://artifacts.apis.io/hickory-and-company/hosts/hickory-and-company-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hickory-and-company-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://hickory.co/media/2026/16558258-ai-governance-slides.pdf
- group: auth
  href: https://artifacts.apis.io/hickory-and-company/security/hickory-and-company-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hickory-and-company-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hickory-and-company/security/hickory-and-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hickory-and-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hickory.co
- group: other
  title: ''
  type: Leadership
  url: https://hickory.co/team
- group: company
  title: ''
  type: Careers
  url: https://hickory.co/careers
- group: operate
  title: ''
  type: Contact
  url: https://hickory.co/contact
- group: start
  title: ''
  type: Demo
  url: https://hickory.co/book-a-demo
- group: other
  title: ''
  type: Resources
  url: https://hickory.co/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hickory.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hickory.co/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hickoryco
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/hickoryco
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@hickoryco
created: '2026-12-16'
description: Hickory & Company (Hickory) builds an AI platform for compliance, BSA/AML and banking operations teams at sponsor banks, community banks, credit unions, scaled fintechs and new fintech programs. Its Analyst Studio answers data pulls with cited sources, Automated Workflows gather and review documentation for complaints, audit requests and testing populations for human approval, and a Tailored Knowledge Base answers regulatory and policy questions specific to the institution. Hickory states customer data never reaches a model and all workflows run in an audited system. Backed by Y Combinator.
image: https://hickory.co/apple-touch-icon.png
layout: provider
modified: '2026-12-16'
name: Hickory & Company
nav: Providers
network: true
overview: 'Hickory & Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, BSA/AML, Banking, and Fintech.


  Hickory & Company''s developer surface includes YouTube channel and 15 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 20.4
      score: 13.8
      weight: 0.15
    base: 10.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.49
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 51.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hickory & Company Domain Security
  slug: hickory-and-company-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Hickory & Company Trust Center
  slug: hickory-and-company-trust-center
  summary_line: trust center published
slug: hickory-and-company
tags:
- Company
- Compliance
- BSA/AML
- Banking
- Fintech
- Artificial Intelligence
- RegTech
- Credit Union
website: https://hickory.co
---
