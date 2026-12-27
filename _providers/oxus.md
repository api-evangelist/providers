---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    markdown_negotiation: true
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
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.oxus-ai.com/security
- group: design
  href: https://artifacts.apis.io/oxus/conformance/oxus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oxus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oxus/llms/oxus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oxus-llms.txt
- group: other
  href: https://artifacts.apis.io/oxus/hosts/oxus-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oxus-hosts.yml
- group: other
  href: https://artifacts.apis.io/oxus/vendors/oxus-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oxus-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.oxus-ai.com/security
- group: docs
  title: ''
  type: Documentation
  url: https://www.oxus-ai.com/guides
- group: auth
  href: https://artifacts.apis.io/oxus/security/oxus-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/oxus-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/oxus/security/oxus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oxus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oxus-ai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.oxus-ai.com/insights
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oxus-ai.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.oxus-ai.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/oxus-ai-inc
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@oxus-ai
- group: company
  title: ''
  type: Careers
  url: https://www.oxus-ai.com/careers
- group: other
  title: ''
  type: DataResidency
  url: https://www.oxus-ai.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.oxus-ai.com/privacy
coverage:
  checked: '2026-12-23'
  detail: oxus-ai.com is a demo-led internal-audit SaaS whose llms.txt, sitemap, platform and security pages describe no API, SDK or developer docs, and api.oxus-ai.com answers 404 at its root.
  evidence:
  - status: 200
    url: https://www.oxus-ai.com/llms.txt
  - status: 200
    url: https://www.oxus-ai.com/sitemap.xml
  - status: 404
    url: https://api.oxus-ai.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Oxus (Oxus AI, Inc.) is a Y Combinator-backed San Francisco company building an AI platform for internal audit. It executes work across the audit lifecycle - risk assessment and scoping, audit planning, process narratives and flowcharts from walkthroughs, SOX ITGC/ITAC and business process control testing, key reports and IPE, SOC report review, reporting, issue remediation and SOX 302 certifications - with every conclusion linked to source evidence and signed off by a human reviewer. It is offered Oxus-hosted, in a private VPC or on-premises, and publishes no public developer API.
image: https://www.oxus-ai.com/opengraph-image?ff72990aaa9d5b5a
layout: provider
modified: '2026-12-23'
name: Oxus
nav: Providers
network: true
overview: 'Oxus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Internal Audit, SOX Compliance, Artificial Intelligence, and Governance Risk and Compliance.


  Oxus'' developer surface includes documentation, engineering blog, support, YouTube channel, and 14 more developer resources.'
plans:
- name: Oxus Plans Pricing
  plan_count: 0
  slug: oxus-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Oxus Rate Limits
  slug: oxus-rate-limits
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.82
      facet: regulatory
      mean: 15.1
      score: 27.2
      weight: 0.15
    base: 16.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.29
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 9.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Oxus Domain Security
  slug: oxus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Oxus Trust Center
  slug: oxus-trust-center
  summary_line: SOC 2
slug: oxus
tags:
- Company
- Internal Audit
- SOX Compliance
- Artificial Intelligence
- Governance Risk and Compliance
- Audit Automation
website: https://oxus-ai.com/
---
