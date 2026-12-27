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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Blee provides an AI‑first marketing compliance platform with API endpoints for content scanning and compliance decisions. Documentation is available on the website.
  name: Blee API
  slug: blee-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.blee.com/security
- group: auth
  href: https://artifacts.apis.io/blee/well-known/blee-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/blee-security.txt
- group: agent
  href: https://artifacts.apis.io/blee/well-known/blee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/blee-well-known.yml
- group: other
  href: https://artifacts.apis.io/blee/hosts/blee-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blee-hosts.yml
- group: other
  href: https://artifacts.apis.io/blee/vendors/blee-vendors.yml
  title: ''
  type: Vendors
  url: vendors/blee-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.blee.com/legal/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.blee.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.blee.com/legal/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.blee.com/resources/news
- group: auth
  href: https://artifacts.apis.io/blee/security/blee-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/blee-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/blee/security/blee-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/blee-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/blee/security/blee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.blee.com
coverage:
  checked: '2026-12-11'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 200
    url: https://www.blee.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Blee provides an AI‑first marketing compliance platform that helps brands ensure their content meets regulatory and brand guidelines before publishing. Leveraging large‑language models, Blee scans copy, images and videos against customizable rule sets, offering real‑time suggestions and automated remediation. The service integrates with major marketing stacks, supports multi‑language content, and logs compliance decisions for audit trails, aiming to reduce legal risk and streamline approval workflows for agencies and enterprises alike.
image: https://cdn.prod.website-files.com/69cd0eacd313bf980b0cc750/69fb22ee360bdb2044a28ee0_home-opne-graph.png
layout: provider
modified: '2026-12-10'
name: Blee
nav: Providers
network: true
overview: Blee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Marketing, Compliance, and Content.
random_paper: 8
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 14.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.36
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 16.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blee Domain Security
  slug: blee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Blee Vulnerability Disclosure
  slug: blee-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Blee Trust Center
  slug: blee-trust-center
  summary_line: SOC 2
slug: blee
tags:
- Company
- Artificial Intelligence
- Marketing
- Compliance
- Content
- Automation
website: https://www.blee.com
---
