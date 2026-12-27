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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/jellyfish/security/jellyfish-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jellyfish-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/jellyfish/security/jellyfish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jellyfish-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/jellyfish/security/jellyfish-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jellyfish-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://jellyfish.co/learn/trust-center/security-advisories-and-bulletins/
- group: auth
  title: ''
  type: Compliance
  url: https://jellyfish.co/learn/trust-center/
- group: company
  title: ''
  type: Website
  url: https://jellyfish.co
- group: commercial
  title: ''
  type: Pricing
  url: https://jellyfish.co/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.jellyfish.co/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.jellyfish.co/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://app.jellyfish.co/account/login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jellyfish.co/library/privacy-policy/
- group: other
  href: https://artifacts.apis.io/jellyfish/privacy/jellyfish-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jellyfish-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jellyfish/compliance/jellyfish-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jellyfish-compliance.yml
created: '2026-07-17'
description: Jellyfish is a software engineering intelligence (SEI) platform that turns data from developer tools — issue trackers (Jira, Linear, Azure Boards), source control and CI/CD (GitHub, Azure DevOps), and AI coding assistants (Claude Code, Cursor, GitHub Copilot, Amazon Q, Gemini Code Assist) — into productivity and business-impact insights for R&D leaders. The platform measures AI adoption, engineering allocation, and delivery across the software development lifecycle through a Data Hub, extensible dashboards, and AI-assisted custom queries. Jellyfish is an enterprise, demo-gated product with no public self-service API; data access is delivered through the product and its integrations rather than a documented developer API. Backed by Accel, Insight Partners, and Wing Venture Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jellyfish.png
layout: provider
modified: '2026-07-19'
name: Jellyfish
nav: Providers
network: true
overview: 'Jellyfish is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Productivity, Engineering Intelligence, Engineering Management, and Developer Productivity.


  Jellyfish''s developer surface includes pricing, engineering blog, support, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 17.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 17.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jellyfish/jellyfish-2026-07-25T223127.png
security:
- kind: domain-security
  name: Jellyfish Domain Security
  slug: jellyfish-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Jellyfish Vulnerability Disclosure
  slug: jellyfish-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Jellyfish Trust Center
  slug: jellyfish-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, ISO 27001, CSA STAR, GDPR, NIST Cybersecurity Framework
slug: jellyfish
tags:
- Company
- Productivity
- Engineering Intelligence
- Engineering Management
- Developer Productivity
- Software Development
- DevOps
- Analytics
website: https://jellyfish.co
---
