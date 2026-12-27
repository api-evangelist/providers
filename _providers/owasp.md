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
    agent_skills: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Open Worldwide Application Security Project providing resources, tools, projects, and standards for application and web security.
  name: OWASP
  slug: owasp
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/owasp/plans/owasp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/owasp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/owasp/rate-limits/owasp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/owasp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/owasp/finops/owasp-finops.yml
  title: ''
  type: FinOps
  url: finops/owasp-finops.yml
- group: auth
  href: https://artifacts.apis.io/owasp/security/owasp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/owasp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/owasp/security/owasp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owasp-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://owasp.org/feed.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/owasp
- group: company
  title: ''
  type: Website
  url: https://owasp.org/
- group: docs
  title: ''
  type: Documentation
  url: https://owasp.org/projects/
- group: operate
  title: ''
  type: Community
  url: https://owasp.org/slack/invite
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OWASP
- group: operate
  title: ''
  type: Support
  url: https://owasp.org/contact/
- group: other
  title: ''
  type: Foundation
  url: https://owasp.org/www-policy/
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/OWASP/apicheck/blob/2a4b1d884867ff9674d84d6e2108bf9e046835ee/tools-edge/oas-checker/spectral.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/owasp/wrongsecrets
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/owasp/secure-agent-playbook
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/owasp/legacy2mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/owasp/AI-Threat-Modeler
created: '2026-03-16'
description: The Open Worldwide Application Security Project (OWASP) is a nonprofit foundation that works to improve the security of software through community-led open source projects, hundreds of chapters worldwide, and educational resources. OWASP does not provide a centralized public API, but maintains many open source projects, standards (such as the OWASP Top 10 and ASVS), and tools (such as ZAP) that include APIs.
finops:
- has_sources: false
  method: generated
  name: OWASP Finops
  primary_unit: request
  service_category: API
  slug: owasp-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/owasp.png
layout: provider
modified: '2026-04-28'
name: OWASP
nav: Providers
network: true
overview: 'OWASP is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Application Security, Open Source, Security, Web Security, and Standards.


  The OWASP catalog on APIs.io includes 1 Spectral governance ruleset.


  OWASP''s developer surface includes engineering blog, documentation, support, and 15 more developer resources.'
plans:
- name: OWASP Plans Pricing
  plan_count: 3
  slug: owasp-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: OWASP Rate Limits
  slug: owasp-rate-limits
rules:
- authorship: provider
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: OWASP — apicheck rules
  rule_count: 23
  severity_counts:
    error: 9
    hint: 5
    info: 0
    warn: 9
  slug: owasp-apicheck-spectral-rules
score:
  band: emerging
  composite: 19.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 19.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 53.0
    catalog_earned_first_party: 15.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 45.5
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 57.1
    operational_transparency: 21.4
  previous_composite: 19.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/owasp/owasp-2026-06-20T191244.png
security:
- kind: domain-security
  name: OWASP Domain Security
  slug: owasp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OWASP Vulnerability Disclosure
  slug: owasp-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: owasp
tags:
- Application Security
- Open Source
- Security
- Web Security
- Standards
website: https://owasp.org/
---
