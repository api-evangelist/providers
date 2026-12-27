---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Proctorio Agentic Access
  operation_count: 3
  slug: proctorio-agentic-access
  summary_line: 3 operations · 3 acting
api_count: 1
apis:
- description: After an exam attempt is submitted, Proctorio POSTs an HMAC-signed JSON webhook to the integrating platform's endpoint carrying the attempt id, user id, an overall suspicion score, submission metadata
  name: Proctorio Result Webhooks (v2/v3)
  slug: proctorio-webhooks
- baseURL: https://{region}{endpoint}.com
  baseurl_source: declared
  description: Generate signed launch URLs for proctored exam sessions.
  name: Proctorio Launch API
  slug: proctorio-launch-api
artifact_total: 13
collections:
- collection_type: open
  name: Proctorio API (v2) Launch API
  slug: open-proctorio-launch-api
- collection_type: open
  name: Proctorio Launch API (v2)
  slug: open-proctorio
common:
- group: other
  href: https://artifacts.apis.io/proctorio/capabilities/proctorio-capability-edges.yml
  title: Proctorio Business Capability Map
  type: CapabilityMap
  url: capabilities/proctorio-capability-edges.yml
- group: company
  title: ''
  type: Blog
  url: https://proctorio.com/blog
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/proctorio/API/issues
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/proctorio/API/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/proctorio/agentic-access/proctorio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proctorio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/proctorio/security/proctorio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/proctorio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/proctorio/security/proctorio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proctorio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proctorio/security/proctorio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proctorio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/proctorio/authentication/proctorio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proctorio-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/proctorio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/proctorio-incorporated
- group: company
  title: ''
  type: Website
  url: https://proctorio.com
- group: docs
  title: ''
  type: Documentation
  url: https://proctorio.com/about/integration
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/proctorio/API
- group: commercial
  href: https://artifacts.apis.io/proctorio/plans/proctorio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proctorio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/proctorio/rate-limits/proctorio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proctorio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/proctorio/finops/proctorio-finops.yml
  title: ''
  type: FinOps
  url: finops/proctorio-finops.yml
- group: operate
  title: ''
  type: Changelog
  url: https://changes.proctorio.com/
created: '2026-07-05'
description: Proctorio is a remote proctoring and learning-integrity platform that secures online exams with automated recording (video, audio, screen, web traffic), identity verification, lockdown-browser behavior controls, and post-exam suspicion scoring with behavioral flags. Proctorio is delivered primarily as an LMS-embedded integration - LTI 1.1 and LTI 1.3 for Canvas, Blackboard, Brightspace (D2L), Moodle, and ILIAS - so most institutions never touch a REST API directly. For assessment platforms that are not LMS-native, Proctorio also exposes a partner/integration REST API (v2) that generates signed exam launch URLs for candidates, reviewers, and live proctors, plus HMAC-signed result webhooks (v2/v3) that deliver the exam suspicion score and behavioral flags back to the integrating platform. API access is gated - the consumer key, secret key, and region-specific API endpoint are provisioned by a Proctorio representative per institution or partner - but the endpoint paths, request
  bodies, and webhook payloads are documented publicly in Proctorio's official Apache-2.0 .NET client (github.com/proctorio/API).
finops:
- has_sources: true
  method: generated
  name: Proctorio Finops
  primary_unit: ''
  service_category: Education and Assessment
  slug: proctorio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/proctorio.png
layout: provider
modified: '2026-10-06'
name: Proctorio
nav: Providers
network: true
overview: 'Proctorio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Launch API, and 1 more. Tagged areas include Online Proctoring, Remote Proctoring, Exam Integrity, Assessment, and EdTech.


  The Proctorio catalog on APIs.io includes 1 Spectral governance ruleset.


  Proctorio''s developer surface includes engineering blog, authentication, documentation, changelog, and 14 more developer resources.'
plans:
- name: Proctorio Plans Pricing
  plan_count: 3
  slug: proctorio-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 4
  name: Proctorio Rate Limits
  slug: proctorio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Proctorio API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: proctorio-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.1
      facet: regulatory
      mean: 18.4
      score: 25.7
      weight: 0.15
    - against: base
      contribution: -3.33
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.4
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 56.7
    developer_ergonomics: 24.4
    discoverability: 73.2
    operational_transparency: 21.4
  open_source:
    applies: true
    score: 0.0
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/proctorio/proctorio-2026-10-11T192824.png
security:
- kind: authentication
  name: Proctorio Authentication
  slug: proctorio-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Proctorio Domain Security
  slug: proctorio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Proctorio Vulnerability Disclosure
  slug: proctorio-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Proctorio Trust Center
  slug: proctorio-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27018, PCI DSS
slug: proctorio
tags:
- Online Proctoring
- Remote Proctoring
- Exam Integrity
- Assessment
- EdTech
- LTI
- LMS Integration
- Learning Integrity
website: https://proctorio.com
---
