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
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 16.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/venice/security/venice-trust-center.yml
  title: ''
  type: Compliance
  url: security/venice-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/venice/security/venice-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/venice-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/venice/security/venice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.venice.io/
- group: company
  title: ''
  type: Blog
  url: https://www.venice.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.venice.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.venice.io/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://www.venice.io/book-a-demo
- group: company
  title: ''
  type: Careers
  url: https://www.venice.io/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/venice-io/
- group: commercial
  href: https://artifacts.apis.io/venice/terms/venice-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/venice-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/venice/privacy/venice-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/venice-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/venice/eligibility/venice-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/venice-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/venice/data-license/venice-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/venice-data-license.yml
created: '2026-07-17'
description: Venice is an enterprise privileged access management (PAM) platform built for the AI era, delivering zero standing access across human, machine, and AI-driven identities. Founded by Rotem Lurie (CEO) and Or Vaknin (CTO) and operating out of Tel Aviv and New York, Venice discovers and controls privileged access across the enterprise and removes standing privileges entirely, so that only the right identities reach critical systems and only for the moments they should. The company emerged from stealth in February 2026 with $33M in funding led by IVP with participation from Index Ventures. As an early-stage security vendor it publishes a marketing site, blog, and a public trust center, but does not yet expose a public developer API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/venice.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.venice.io over HTTP.
  name: Venice MCP Server
  slug: venice
modified: '2026-07-21'
name: Venice
nav: Providers
network: true
overview: 'Venice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Privileged Access Management, Identity Security, and Zero Trust.


  Venice''s developer surface includes engineering blog, signup flow, and 12 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 16.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.98
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 17.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/venice/venice-2026-09-02T165636.png
security:
- kind: domain-security
  name: Venice Domain Security
  slug: venice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Venice Trust Center
  slug: venice-trust-center
  summary_line: SOC 2, GDPR
slug: venice
tags:
- Company
- Security
- Privileged Access Management
- Identity Security
- Zero Trust
- Identity and Access Management
- Cybersecurity
website: https://www.venice.io/
---
