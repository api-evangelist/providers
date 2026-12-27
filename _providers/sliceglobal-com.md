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
  title: ''
  type: Compliance
  url: https://www.sliceglobal.com/security
- group: agent
  href: https://artifacts.apis.io/sliceglobal-com/llms/sliceglobal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sliceglobal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sliceglobal-com/hosts/sliceglobal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sliceglobal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sliceglobal-com/vendors/sliceglobal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sliceglobal-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.sliceglobal.com/security
- group: auth
  href: https://artifacts.apis.io/sliceglobal-com/security/sliceglobal-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sliceglobal-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sliceglobal-com/security/sliceglobal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sliceglobal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sliceglobal.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.sliceglobal.com/
- group: operate
  title: ''
  type: Support
  url: https://www.sliceglobal.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.sliceglobal.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sliceglobal.com/plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sliceglobal.com/privacy
- group: other
  href: https://artifacts.apis.io/sliceglobal-com/privacy/sliceglobal-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sliceglobal-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sliceglobal-com/compliance/sliceglobal-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sliceglobal-com-compliance.yml
created: '2026-10-25'
description: Slice provides a global equity compliance and tax platform that helps companies manage cap tables, equity grants, stock options, and related regulatory reporting across multiple jurisdictions. Their SaaS solution automates equity plan administration, share registry, warrant management, and compliance workflows, offering tools for board approvals, 83(b) elections, and global reporting to keep companies tax‑compliant and reduce manual effort.
image: https://cdn.prod.website-files.com/6597df88eb07a4bb88df9119/6ad42e01d131b1b7d7a6031a_image%20(1).png
layout: provider
modified: '2026-10-25'
name: Slice
nav: Providers
network: true
overview: 'Slice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Equity, Compliance, Software-as-a-Service, and Cap Table.


  Slice''s developer surface includes support, engineering blog, pricing, and 12 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 15.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.32
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 16.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sliceglobal-com/sliceglobal-com-2026-11-03T143327.png
security:
- kind: domain-security
  name: Slice Domain Security
  slug: sliceglobal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Slice Trust Center
  slug: sliceglobal-com-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: sliceglobal-com
tags:
- Company
- Equity
- Compliance
- Software-as-a-Service
- Cap Table
website: https://www.sliceglobal.com/
---
