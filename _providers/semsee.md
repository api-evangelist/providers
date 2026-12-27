---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Partner-gated Upload/Download integration that pushes ACORD-based application and submission data from an agency management system (AMS) into the Semsee platform for multi-carrier quoting. No public, '
  name: Semsee Submissions API
  slug: semsee-submissions-api
- description: Partner-gated download of multi-carrier quote results back into an AMS or commercial rater so agents can compare and bind without re-keying. No public endpoint, schema, or base URL is published; acces
  name: Semsee Quotes API
  slug: semsee-quotes-api
- description: Carrier and MGA connectivity through which Semsee routes submissions to 50+ markets via carrier API and RPA integrations, including class-code and market-appetite matching. This is internal platform c
  name: Semsee Carriers API
  slug: semsee-carriers-api
- description: No public webhook or event-notification surface is documented by Semsee. This entry is a placeholder reflecting that event-driven callbacks, if they exist, are part of a private partner integration an
  name: Semsee Webhooks API
  slug: semsee-webhooks-api
artifact_total: 12
collections:
- collection_type: open
  name: Semsee API
  slug: open-semsee
common:
- group: auth
  href: https://artifacts.apis.io/semsee/security/semsee-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/semsee-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/semsee/security/semsee-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/semsee-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/semsee/security/semsee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/semsee-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/semsee
- group: company
  title: ''
  type: Website
  url: https://www.semsee.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.semsee.com
- group: commercial
  href: https://artifacts.apis.io/semsee/plans/semsee-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/semsee-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/semsee/rate-limits/semsee-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/semsee-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/semsee/finops/semsee-finops.yml
  title: ''
  type: FinOps
  url: finops/semsee-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://semsee.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/semsee/compliance/semsee-compliance.yml
  title: ''
  type: Attestations
  url: compliance/semsee-compliance.yml
created: '2026-06-25'
description: Semsee is a digital small-commercial insurance quoting platform built on the SEMCI (Single Entry, Multiple Company Interface) principle, connecting independent agents to 50+ carriers and MGAs across multiple lines of business via API and RPA integrations. The platform handles submissions, multi-carrier quoting, proposals, and binding. Semsee exposes a partner Upload/Download (AMS) integration capability and SSO rather than a public, self-serve developer API. Semsee was acquired by iBynd in March 2026.
finops:
- has_sources: true
  method: generated
  name: Semsee Finops
  primary_unit: ''
  service_category: Insurance Technology
  slug: semsee-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/semsee.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.semsee.com over HTTP.
  name: Semsee MCP Server
  slug: semsee
modified: '2026-06-25'
name: Semsee
nav: Providers
network: true
overview: 'Semsee publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Submissions API, Quotes API, Carriers API, and 1 more. Tagged areas include Insurance, Insurtech, Commercial Insurance, Quoting, and Submissions.


  Semsee''s developer surface includes documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Semsee Plans Pricing
  plan_count: 3
  slug: semsee-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Semsee Rate Limits
  slug: semsee-rate-limits
score:
  band: emerging
  composite: 23.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 16.6
      score: 16.2
      weight: 0.15
    base: 23.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.0
    catalog_earned_first_party: 0.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 33.2
    developer_ergonomics: 15.8
    discoverability: 68.3
    operational_transparency: 14.3
  previous_composite: 23.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/semsee/semsee-2026-09-02T154832.png
security:
- kind: domain-security
  name: Semsee Domain Security
  slug: semsee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Semsee Vulnerability Disclosure
  slug: semsee-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Semsee Trust Center
  slug: semsee-trust-center
  summary_line: SOC 2, GDPR
slug: semsee
tags:
- Insurance
- Insurtech
- Commercial Insurance
- Quoting
- Submissions
website: https://www.semsee.com
---
