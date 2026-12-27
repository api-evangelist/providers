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
api_count: 1
apis:
- description: 'Wireshark is a free and open-source network protocol analyzer that captures and interactively browses network traffic. It supports hundreds of protocols, runs on multiple platforms, and provides deep '
  name: Wireshark
  slug: wireshark
artifact_total: 24
common:
- group: commercial
  href: https://artifacts.apis.io/wireshark/plans/wireshark-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wireshark-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wireshark/rate-limits/wireshark-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wireshark-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wireshark/finops/wireshark-finops.yml
  title: ''
  type: FinOps
  url: finops/wireshark-finops.yml
- group: auth
  href: https://artifacts.apis.io/wireshark/security/wireshark-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wireshark-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wireshark/security/wireshark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wireshark-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wireshark.org
- group: docs
  title: ''
  type: Documentation
  url: https://www.wireshark.org/docs/
- group: company
  title: ''
  type: Blog
  url: https://blog.wireshark.org
- group: operate
  title: ''
  type: FAQ
  url: https://www.wireshark.org/faq.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/wireshark/wireshark
- group: build
  title: ''
  type: GitLab
  url: https://gitlab.com/wireshark/wireshark
- group: operate
  title: ''
  type: Support
  url: https://ask.wireshark.org
- group: other
  title: ''
  type: Downloads
  url: https://www.wireshark.org/download.html
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://www.wireshark.org/docs/relnotes/
- group: operate
  title: ''
  type: Forums
  url: https://www.wireshark.org/lists/
created: '2025-01-08'
description: Wireshark is the world's foremost and widely-used free and open-source network protocol analyzer. It lets you capture and interactively browse the traffic running on a computer network. Wireshark provides a powerful dissector framework with a Lua scripting API, C/C++ plugin architecture, TShark command-line tools, and the libwireshark library for developers building network analysis tools.
features:
- description: Capture live network traffic from multiple interfaces simultaneously using libpcap/Npcap.
  name: Packet Capture
- description: Analyze hundreds of protocols with full decode of packet fields and values.
  name: Deep Packet Inspection
- description: Powerful filter language for drilling into captured traffic.
  name: Display Filters
- description: Extend Wireshark with custom dissectors, listeners, and menus using the Lua API.
  name: Lua Scripting
- description: Write C/C++ plugins to add support for new protocols.
  name: Dissector Plugins
- description: Command-line version of Wireshark for scripting and automation.
  name: TShark CLI
- description: Plugin API to add custom capture sources to Wireshark.
  name: Extcap Interface
- description: Library for reading and writing capture file formats including pcap and pcapng.
  name: Wiretap Library
finops:
- has_sources: false
  method: generated
  name: Wireshark Finops
  primary_unit: request
  service_category: API
  slug: wireshark-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wireshark.png
integrations:
- description: Command-line packet analyzer that uses the same dissection engine as Wireshark.
  name: TShark
- description: Minimal capture utility used by Wireshark and TShark.
  name: dumpcap
- description: Utility for editing and converting capture files.
  name: editcap
- description: Scripting language embedded in Wireshark for custom protocol dissectors.
  name: Lua
- description: Packet capture libraries used by Wireshark on Unix and Windows respectively.
  name: libpcap/Npcap
layout: provider
modified: '2026-05-03'
name: Wireshark
nav: Providers
network: true
overview: 'Wireshark is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Debugging, Network Analysis, Open Source, Packet Capture, and Protocol Analysis.


  Wireshark''s developer surface includes documentation, engineering blog, FAQ, GitHub presence, support, release notes, and 9 more developer resources.'
plans:
- name: Wireshark Plans Pricing
  plan_count: 3
  slug: wireshark-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 5
  name: Wireshark Rate Limits
  slug: wireshark-rate-limits
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 20.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.09
  coverage:
    artifact_dirs: 8
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 57.1
    operational_transparency: 35.7
  previous_composite: 20.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wireshark/wireshark-2026-06-20T201522.png
security:
- kind: domain-security
  name: Wireshark Domain Security
  slug: wireshark-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wireshark Vulnerability Disclosure
  slug: wireshark-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: wireshark
tags:
- Debugging
- Network Analysis
- Open Source
- Packet Capture
- Protocol Analysis
- Security
use_cases:
- description: Diagnose latency, packet loss, and protocol errors in live or captured traffic.
  name: Network Troubleshooting
- description: Inspect raw HTTP, gRPC, and WebSocket API requests and responses at the packet level.
  name: API Traffic Debugging
- description: Develop and test new network protocols using Wireshark dissectors.
  name: Protocol Development
- description: Analyze network traffic for intrusion indicators and malicious patterns.
  name: Security Analysis
- description: Learn networking concepts by capturing and examining real protocol exchanges.
  name: Education
website: https://www.wireshark.org
---
