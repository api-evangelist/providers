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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.casco.com/
- group: agent
  href: https://artifacts.apis.io/casco/llms/casco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/casco-llms.txt
- group: agent
  href: https://artifacts.apis.io/casco/well-known/casco-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/casco-well-known.yml
- group: other
  href: https://artifacts.apis.io/casco/hosts/casco-hosts.yml
  title: ''
  type: Hosts
  url: hosts/casco-hosts.yml
- group: other
  href: https://artifacts.apis.io/casco/vendors/casco-vendors.yml
  title: ''
  type: Vendors
  url: vendors/casco-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://casco.com/terms
- group: operate
  title: ''
  type: Support
  url: https://casco.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.casco.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://casco.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://casco.com/blog
- group: auth
  href: https://artifacts.apis.io/casco/security/casco-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/casco-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/casco/security/casco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/casco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://casco.com
coverage:
  checked: '2026-12-13'
  detail: No public API documentation or machine-readable contract discovered; only login portal present.
  evidence:
  - status: 503
    url: https://api.casco.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-12-13'
description: Casco provides an AI‑native application security platform that continuously performs AI‑driven pentesting, threat modeling, bug bounty triage, code security analysis, dependency management, and compliance automation. Leveraging advanced machine‑learning models, it helps development teams identify and remediate vulnerabilities in real time, integrating with CI/CD pipelines and offering comprehensive reporting for security and compliance stakeholders.
image: https://casco.com/og/marketing-v1/home.png
layout: provider
modified: '2026-12-13'
name: Casco
nav: Providers
network: true
overview: 'Casco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Application Security, Artificial Intelligence, and DevOps.


  Casco''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 14.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 15.5
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: Casco Domain Security
  slug: casco-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Casco Trust Center
  slug: casco-trust-center
  summary_line: SOC 2, FedRAMP
slug: casco
tags:
- Company
- Security
- Application Security
- Artificial Intelligence
- DevOps
website: https://casco.com
---
