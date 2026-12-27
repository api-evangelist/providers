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
- group: auth
  href: https://artifacts.apis.io/evenup/security/evenup-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/evenup-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/evenup/security/evenup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evenup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.evenuplaw.com
- group: company
  title: ''
  type: About
  url: https://www.evenuplaw.com/about
- group: other
  title: ''
  type: Products
  url: https://www.evenuplaw.com/products
- group: company
  title: ''
  type: Blog
  url: https://www.evenuplaw.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.evenuplaw.com/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.evenuplaw.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.evenuplaw.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/evenup
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/evenuplaw
- group: other
  href: https://artifacts.apis.io/evenup/compliance/evenup-compliance.yml
  title: ''
  type: Attestations
  url: compliance/evenup-compliance.yml
created: '2026-05-23'
description: EvenUp is a SaaS company building proactive AI for personal-injury law firms, spanning the full case lifecycle from intake and treatment management through demand drafting, negotiation, discovery, and trial support. The platform combines AI drafting, communication agents, medical record management, proactive workflows, and executive analytics on top of integrations with popular case-management systems. EvenUp reports serving more than 2,000 personal-injury firms and processing roughly 10,000 cases per week, with more than $10B in damages claimed through the platform. The company is venture-funded (Series E) at a $2B+ valuation, with backing from Bessemer, B Capital, Bain Capital, Lightspeed, Premji Invest, and others. EvenUp does not publish a public developer portal; integrations are delivered through case-management partner connectors rather than a self-serve API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/evenup.png
layout: provider
modified: '2026-05-23'
name: EvenUp
nav: Providers
network: true
overview: 'EvenUp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Legal, Legal Tech, Personal Injury, Plaintiff Law, and Case Management.


  EvenUp''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 12.1
      score: 5.5
      weight: 0.15
    base: 7.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.59
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/evenup/evenup-2026-06-20T180904.png
security:
- kind: domain-security
  name: EvenUp Domain Security
  slug: evenup-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: EvenUp Trust Center
  slug: evenup-trust-center
  summary_line: SOC 2, HIPAA
slug: evenup
tags:
- Legal
- Legal Tech
- Personal Injury
- Plaintiff Law
- Case Management
- Demand Letters
- Medical Records
- AI Drafting
- Workflow Automation
- Settlement
- Litigation
- Software-as-a-Service
website: https://www.evenuplaw.com
---
