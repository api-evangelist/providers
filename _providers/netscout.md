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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 8
apis:
- description: RESTful interface for the nGeniusONE platform, enabling network performance monitoring, analytics, and service assurance automation.
  name: Netscout nGeniusONE API
  slug: ngeniusone
- description: REST API for DDoS detection, mitigation, and threat intelligence on the Arbor Sightline platform. Provides programmatic access to alerts, mitigations, routers, managed objects, and annotations via a J
  name: Netscout Arbor Sightline SP REST API
  slug: arbor-sightline
- description: Open API surface for the Omnis Cyber Intelligence NDR platform, enabling network investigation and adding network context to third-party alerts from SIEM and EDR systems using historical network metad
  name: Netscout Omnis Cyber Intelligence API
  slug: omnis-cyber-intelligence
- description: Programmatic interface to deep packet inspection data and network flow analytics from InfiniStreamNG appliances. Feeds ASI Smart Data metadata to analytics stacks for service assurance, application pe
  name: Netscout InfiniStreamNG API
  slug: infinistreamng
- description: REST API for Arbor Edge Defense (AED), an inline security appliance deployed at the network perimeter that provides stateless, on-premises DDoS protection. Enables programmatic management of inbound a
  name: Netscout Arbor Edge Defense API
  slug: arbor-edge-defense
- description: API for the Arbor Threat Mitigation System (TMS), the carrier-class DDoS mitigation solution that works with Arbor Sightline to surgically remove DDoS attack traffic from network flows. Provides progr
  name: Netscout Arbor Threat Mitigation System API
  slug: arbor-tms
- description: API surface for nGeniusPULSE, Netscout's synthetic testing and active monitoring platform. nGeniusPULSE uses nPoint test agents deployed across LAN, WAN, Wi-Fi, VPN, data centers, and cloud environmen
  name: Netscout nGeniusPULSE API
  slug: ngeniuspulse
- description: REST and Kafka interfaces for the nGenius Business Analytics platform, enabling service providers to export enriched ASI Smart Data to third-party data lakes, applications, and analytics platforms for
  name: Netscout nGenius Business Analytics API
  slug: ngenius-business-analytics
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/netscout/plans/netscout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/netscout-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/netscout/rate-limits/netscout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/netscout-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/netscout/finops/netscout-finops.yml
  title: ''
  type: FinOps
  url: finops/netscout-finops.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/arbor/aedansible/issues
- group: auth
  href: https://artifacts.apis.io/netscout/security/netscout-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/netscout-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/netscout/security/netscout-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/netscout-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/netscout/security/netscout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/netscout-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/netscout
- group: start
  title: ''
  type: Portal
  url: https://my.netscout.com/Pages/overview.aspx
- group: docs
  title: ''
  type: Documentation
  url: https://www.netscout.com/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.netscout.com/legal/terms-and-conditions
- group: commercial
  title: ''
  type: Website Terms of Use
  url: https://www.netscout.com/legal/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.netscout.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Legal
  url: https://www.netscout.com/legal
- group: operate
  title: ''
  type: Contact
  url: https://www.netscout.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.netscout.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.netscout.com/support-services
- group: company
  title: ''
  type: Website
  url: https://www.netscout.com
- group: start
  title: ''
  type: Login
  url: https://my.netscout.com/Pages/overview.aspx
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/arbor
- group: auth
  title: ''
  type: Security
  url: https://www.netscout.com/data-privacy-and-trust-center
- group: build
  title: ''
  type: Integrations
  url: https://www.netscout.com/partner
- group: other
  href: https://artifacts.apis.io/netscout/privacy/netscout-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/netscout-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/netscout/compliance/netscout-compliance.yml
  title: ''
  type: Attestations
  url: compliance/netscout-compliance.yml
created: '2025-01-20'
description: Netscout provides service assurance, cybersecurity, and DDoS protection solutions. Their products enable network visibility, threat intelligence, and performance monitoring across hybrid and cloud environments. Several Netscout products expose REST APIs and integration interfaces for observability, security automation, and analytics workflows.
finops:
- has_sources: false
  method: generated
  name: Netscout Finops
  primary_unit: request
  service_category: API
  slug: netscout-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/netscout.png
layout: provider
modified: '2026-04-28'
name: Netscout
nav: Providers
network: true
overview: 'Netscout is listed with 8 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Cybersecurity, DDoS Protection, Network Monitoring, Network Performance, and Service Assurance.


  Netscout''s developer surface includes developer portal, documentation, legal docs, engineering blog, support, and 19 more developer resources.'
plans:
- name: Netscout Plans Pricing
  plan_count: 3
  slug: netscout-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Netscout Rate Limits
  slug: netscout-rate-limits
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    base: 28.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 69.6
    operational_transparency: 21.4
  previous_composite: 30.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/netscout/netscout-2026-06-20T190205.png
security:
- kind: domain-security
  name: Netscout Domain Security
  slug: netscout-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Netscout Vulnerability Disclosure
  slug: netscout-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Netscout Trust Center
  slug: netscout-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, PCI DSS, GDPR
slug: netscout
tags:
- Cybersecurity
- DDoS Protection
- Network Monitoring
- Network Performance
- Service Assurance
- Threat Intelligence
website: https://www.netscout.com
---
