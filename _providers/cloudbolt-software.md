---
access_model:
  confidence: medium
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/cloudbolt-software/plans/cloudbolt-software-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudbolt-software-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cloudbolt-software/changelog/cloudbolt-software-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cloudbolt-software-changelog.yml
- group: auth
  href: https://artifacts.apis.io/cloudbolt-software/authentication/cloudbolt-software-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudbolt-software-authentication.yml
- group: agent
  href: https://artifacts.apis.io/cloudbolt-software/llms/cloudbolt-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudbolt-software-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudbolt-software/well-known/cloudbolt-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudbolt-software-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudbolt-software/hosts/cloudbolt-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cloudbolt-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/cloudbolt-software/vendors/cloudbolt-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cloudbolt-software-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cloudbolt.io/
- group: start
  title: ''
  type: SignUp
  url: https://www.cloudbolt.io/register-a-deal/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cloudbolt.io/news/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.cloudbolt.io/docs/cbp/whats-new/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.cloudbolt.io/docs/cmp/get-started/complete-initial-setup/index
- group: auth
  href: https://artifacts.apis.io/cloudbolt-software/security/cloudbolt-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudbolt-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudbolt.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cloudbolt.io/
- group: operate
  title: ''
  type: Support
  url: https://support.cloudbolt.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudbolt.io/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://www.cloudbolt.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloudbolt.io/pricing/
coverage:
  checked: '2026-12-14'
  detail: Documentation site renders content via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.cloudbolt.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: CloudBolt Software provides a cloud management platform that helps enterprises automate, govern, and optimize their multi‑cloud infrastructure. The solution offers self‑service provisioning, cost‑optimization tools, Kubernetes rightsizing, and integration with VMware and other cloud services. Founded in 2015, CloudBolt serves customers across technology, finance, and service‑provider sectors, delivering a no‑cost edition of its CMP for rapid adoption.
image: https://www.cloudbolt.io/wp-content/uploads/Blogs-copy-33.png
layout: provider
modified: '2026-12-14'
name: CloudBolt Software
nav: Providers
network: true
overview: 'CloudBolt Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud Management, Kubernetes, Cost Optimization, Multi-Cloud, and Automation.


  CloudBolt Software''s developer surface includes changelog, authentication, signup flow, getting-started guide, documentation, support, engineering blog, and 12 more developer resources.'
plans:
- name: CloudBolt Software Plans Pricing
  plan_count: 4
  slug: cloudbolt-software-plans-pricing
random_paper: 8
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.46
      facet: regulatory
      mean: 15.1
      score: 12.0
      weight: 0.15
    base: 27.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.5
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 28.6
  previous_composite: 27.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CloudBolt Software Authentication
  slug: cloudbolt-software-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CloudBolt Software Domain Security
  slug: cloudbolt-software-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cloudbolt-software
tags:
- Cloud Management
- Kubernetes
- Cost Optimization
- Multi-Cloud
- Automation
- Company
website: https://www.cloudbolt.io/
---
